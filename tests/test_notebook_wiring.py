import ast
import json
from pathlib import Path
import re
import unittest
from urllib.error import HTTPError


ROOT = Path(__file__).resolve().parents[1]


def embedded_source(name: str) -> str:
    notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
    cells = "\n".join(
        "".join(cell.get("source", []))
        for cell in notebook.get("cells", [])
        if cell.get("cell_type") == "code"
    )
    matches = re.findall(rf"^{re.escape(name)}\s*=\s*(.+)$", cells, flags=re.MULTILINE)
    if len(matches) != 1:
        raise AssertionError(f"expected exactly one {name} assignment, found {len(matches)}")
    value = ast.literal_eval(matches[0])
    if not isinstance(value, str):
        raise AssertionError(f"{name} must be a string")
    return value


class NotebookSourceSyncTests(unittest.TestCase):
    def test_notebook_code_cell_source_preserves_line_boundaries(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        for index, cell in enumerate(notebook.get("cells", [])):
            if cell.get("cell_type") != "code":
                continue
            lines = cell.get("source", [])
            self.assertTrue(
                all(line.endswith("\n") for line in lines[:-1]),
                f"notebook code cell {index} lost source line boundaries",
            )

    def test_every_notebook_code_cell_compiles(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        for index, cell in enumerate(notebook.get("cells", [])):
            if cell.get("cell_type") == "code":
                compile("".join(cell.get("source", [])), f"notebook-cell-{index}", "exec")

    def test_opencode_runtime_cell_has_real_line_boundaries_and_top_level_function(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cell = next(cell for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime")
        lines = cell.get("source", [])
        self.assertGreater(len(lines), 50)
        self.assertTrue(all(line.endswith("\n") for line in lines[:-1]))
        self.assertTrue(any(line.startswith("def run_opencode_post_triage(") for line in lines))
        self.assertTrue(any(line.startswith("def run_opencode_source_triage(") for line in lines))
        self.assertTrue(any(line.startswith("OPENCODE_BIN = None") for line in lines))

    def test_inventory_http_errors_preserve_status_without_exposing_body(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        tree = ast.parse(runtime)
        helper = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "_opencode_inventory_error_fields")
        namespace = {"HTTPError": HTTPError}
        exec(compile(ast.Module(body=[helper], type_ignores=[]), "inventory-error-helper", "exec"), namespace)
        details = namespace["_opencode_inventory_error_fields"](
            HTTPError("https://opencode.ai/inference/v1/models", 403, "Forbidden", {}, None)
        )
        self.assertEqual(details, {"error_type": "HTTPError", "http_status": 403})
        self.assertEqual(
            namespace["_opencode_inventory_error_fields"](RuntimeError("secret response")),
            {"error_type": "RuntimeError"},
        )

    def test_opencode_runtime_uses_clean_signed_out_kaggle_and_verified_free_fallbacks(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        self.assertIn('Path("/kaggle/working/opencode-clean-home")', runtime)
        self.assertIn('if key.startswith("OPENCODE_"):', runtime)
        self.assertIn('"opencode_api_key_supplied": False', runtime)
        self.assertNotIn('secret_payload.get("OPENCODE_API_KEY")', runtime)
        self.assertNotIn('os.environ["OPENCODE_API_KEY"]', runtime)
        self.assertNotIn('"Authorization": "Bearer "', runtime)
        self.assertIn("https://opencode.ai/inference/v1/models", runtime)
        self.assertIn("clean_signed_out_kaggle_runtime_smoke_v17", runtime)
        for model_id in (
            "opencode/deepseek-v4.1-flash-free",
            "opencode/mimo-v2.6-flash-free",
            "opencode/nemotron-3.5-lightning-free",
            "opencode/nemotron-3.5-super-vl-free",
            "opencode/muse-ember-1.1-free",
            "opencode/flint-v1.1-free",
            "opencode/hy4-flash-free",
        ):
            self.assertIn(model_id, runtime)
        self.assertIn('if reason == "provider_free_limit" and model is None and not files:', runtime)
        self.assertIn("OPENCODE_EXHAUSTED_MODELS.add(candidate_model)", runtime)
        self.assertIn('validated["opencode_model_id"]', runtime)
        self.assertIn('"opencode_model_usage": model_usage', cycle)
        self.assertIn('"opencode_free_model_inventory_status"', cycle)

    def test_notebook_reports_split_monitor_and_crawler_progress_metrics(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        for field in (
            "monitored_communities_total", "monitored_profiles_total",
            "monitor_communities_selected", "monitor_profiles_selected",
            "monitor_communities_scanned", "monitor_profiles_scanned",
            "crawler_communities_total", "crawler_profiles_total",
            "crawler_communities_added", "crawler_profiles_added",
            "crawler_community_triage_assessed", "crawler_profile_triage_assessed",
            "crawler_community_sources_included", "crawler_profile_sources_included",
            "crawler_community_sources_reviewed", "crawler_profile_sources_reviewed",
            "crawler_community_sources_excluded", "crawler_profile_sources_excluded",
            "crawler_community_sources_blocked", "crawler_profile_sources_blocked",
            "crawler_community_samples_blocked", "crawler_profile_samples_blocked",
            "crawler_community_sample_errors", "crawler_profile_sample_errors",
            "crawler_community_sample_posts_fetched", "crawler_profile_sample_posts_fetched",
            "crawler_community_root_pages_attempted", "crawler_profile_root_pages_attempted",
            "crawler_community_root_pages_blocked", "crawler_profile_root_pages_blocked",
            "crawler_communities_selected_for_monitoring",
            "crawler_profiles_selected_for_monitoring",
            "crawler_communities_pending_after", "crawler_profiles_pending_after",
            "prefilter_passed", "opencode_attempted", "opencode_keep",
            "opencode_maybe", "opencode_excluded", "opencode_decision_excluded",
            "high_confidence_gate_passed", "high_confidence_gate_rejected",
            "opencode_triage_errors", "crawler_sample_posts_fetched",
        ):
            self.assertIn('"' + field + '"', module)
        self.assertIn("posts_fetched_total", cycle)
        self.assertIn("guide_registry_communities_configured", cycle)
        self.assertIn('"candidate_queue_claimed_in_run"', "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output")))
        self.assertIn('"candidate_queue_pending_after_claim"', "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output")))
        self.assertIn("UPDATE runs SET metrics_json=?", "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output")))
        self.assertIn("source_decision_counts_by_type", "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output")))
        self.assertIn('"candidate_queue_pending_before"', module)
        self.assertIn('"candidate_queue_pending_after"', module)
        self.assertIn('"stop_reason"', module)
        self.assertIn('"stop_stage"', module)
        self.assertIn("guide_registry_profiles_configured", cycle)
        self.assertIn("opencode_model_request_attempts", cycle)
        run_cycle_start = module.index("def run_preview_cycle(")
        run_cycle = module[run_cycle_start:module.index("\ndef sync_comment_replies(", run_cycle_start)]
        self.assertLess(run_cycle.index('current_stage = "crawler_discovery"'), run_cycle.index('current_stage = "crawler_source_sampling"'))
        self.assertLess(run_cycle.index('current_stage = "crawler_source_sampling"'), run_cycle.index('current_stage = "monitor_wall_triage"'))
        aggregate_start = run_cycle.index("for key in (")
        aggregate = run_cycle[aggregate_start:run_cycle.index('if result.get("stop_reason")', aggregate_start)]
        for field in ("opencode_decision_excluded", "high_confidence_gate_passed", "high_confidence_gate_rejected"):
            self.assertIn(field, aggregate)
        self.assertIn('"vk_requests_count"', cycle)
        self.assertIn("opencode_post_model_request_attempts", cycle)
        self.assertIn("opencode_source_model_request_attempts", cycle)
        self.assertIn("opencode_monitor_decision_budget", cycle)
        self.assertIn("opencode_crawler_decision_budget", cycle)
        self.assertIn('config.get("wall_sources_per_run", 28)', cycle)
        self.assertIn('config.get("discovered_sources_per_run", 10)', cycle)

    def test_notebook_groups_physical_opencode_usage_by_model_task_and_status(self):
        from prototype.vk_monitor import summarize_opencode_model_usage

        rows = [
            {"model_id": "opencode/deepseek-v4.1-flash-free", "context": "post 10", "status": "inference_ok"},
            {"model_id": "opencode/deepseek-v4.1-flash-free", "context": "post 11", "status": "inference_ok"},
            {"model_id": "opencode/deepseek-v4.1-flash-free", "context": "post 12", "status": "provider_free_limit"},
            {"model_id": "opencode/big-pickle", "context": "new source -4", "status": "inference_error"},
            {"model_id": "opencode/mimo-v2.6-flash-free", "context": "visual post 9", "status": "timeout"},
            {"model_id": "opencode/big-pickle", "context": "RKB evidence review post 1", "status": "invalid_json"},
        ]
        summary = summarize_opencode_model_usage(rows)
        grouped = {
            (row["model_id"], row["task_type"], row["status"]): row["attempts"]
            for row in summary["groups"]
        }
        self.assertEqual(summary["total_attempts"], len(rows))
        self.assertEqual(sum(grouped.values()), len(rows))
        self.assertEqual(grouped, {
            ("opencode/big-pickle", "rkb_evidence", "invalid_json"): 1,
            ("opencode/big-pickle", "source", "inference_error"): 1,
            ("opencode/deepseek-v4.1-flash-free", "post", "inference_ok"): 2,
            ("opencode/deepseek-v4.1-flash-free", "post", "provider_free_limit"): 1,
            ("opencode/mimo-v2.6-flash-free", "vision", "timeout"): 1,
        })

        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        embedded = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-embedded-sources"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        self.assertRegex(embedded, r'(?m)^SOURCE_COMMIT = "[0-9a-f]{40}"        expected = (ROOT / "prototype/comment_quality.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("COMMENT_QUALITY_SOURCE"), expected)

    def test_notebook_embeds_exact_vk_monitor_source(self):
        expected = (ROOT / "prototype/vk_monitor.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("VK_MONITOR_SOURCE"), expected)

    def test_kernel_metadata_template_uses_matching_id_slug_and_title(self):
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], metadata["slug"])
        self.assertEqual(metadata["slug"], metadata["title"])
        self.assertEqual(metadata["slug"], "rkb-vk-comments-monitor")

    def test_notebook_uses_only_the_dedicated_rkb_comments_session(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('secret_payload.get("VK_USER_TOKEN_RKB_COMMENTS")', cells)
        self.assertNotIn("VK_SERVICE_TOKEN", cells)
        self.assertNotIn('secret_payload.get("VK_USER_TOKEN")', cells)

    def test_notebook_seeds_multiple_sources_from_guide_registry_without_fixed_channel(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertIn('config.get("sources", [])', cells)
        self.assertIn("source_origin=\"guide_registry\"", cells)
        self.assertIn('source_kind=str(source_spec.get("source_kind")', cells)
        self.assertIn("wall_sources_per_run", cells)
        self.assertIn("users.getSubscriptions", embedded_source("VK_MONITOR_SOURCE"))
        self.assertIn("friends.get", embedded_source("VK_MONITOR_SOURCE"))
        self.assertNotIn("eto_koenig", cells)
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], "rkb-vk-comments-monitor")

    def test_opencode_v2_is_installed_clean_and_runs_inside_kaggle(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn("https://opencode.ai/v2/install", cells)
        self.assertIn('OPENCODE_HOME = Path("/kaggle/working/opencode-clean-home")', cells)
        self.assertIn('"HOME": str(OPENCODE_HOME)', cells)
        self.assertIn('["bash", "-c", "curl -fsSL https://opencode.ai/v2/install | bash"]', cells)
        self.assertNotIn('secret_payload.get("OPENCODE_API_KEY")', cells)
        self.assertNotIn('os.environ["OPENCODE_API_KEY"]', cells)
        self.assertNotIn("UserSecretsClient", cells)
        self.assertIn('OPENCODE_BIN, "--version"', cells)
        self.assertIn('OPENCODE_VERSION.removeprefix("opencode v")', cells)
        self.assertIn('"opencode_runtime": "kaggle"', cells)
        self.assertIn('OPENCODE_BIN, "run", "--standalone"', cells)
        self.assertNotIn("DEV COVEER", cells.upper())

    def test_wall_text_is_persisted_only_after_both_filters(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        start = module.index("def collect_wall(")
        end = module.index("\ndef run_preview_cycle(", start)
        source = module[start:end]
        self.assertLess(source.index("deterministic_post_prefilter("), source.index("triage_post("))
        self.assertLess(source.index("triage_post("), source.index("store.save_wall_page("))
        self.assertIn("high_confidence_comment_candidate(triage)", source)
        self.assertIn('store.mark_scanned(owner, post_id, published_at, "maybe")', source)
        self.assertNotIn("store.save_wall_page(owner, items)", source)
        self.assertIn("scan_marks", module)

    def test_opencode_v2_notebook_records_only_shortlist_outputs(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('"shortlisted_posts_saved"', module)
        self.assertIn('"opencode_assessed"', module)
        self.assertIn('"opencode_cli_version"', cells)
        self.assertIn("historical_anchor", cells)
        self.assertIn("commentability", cells)
        self.assertIn("social_fit", cells)
        self.assertIn("social_fit_reason", cells)
        self.assertIn("срочная помощь", cells) 
        self.assertIn("maybe", cells)

    def test_vk_reader_has_conservative_pacing_and_stops_on_rate_limit(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn("request_delay_range=(2.0, 4.5)", "\n".join(
            "".join(cell.get("source", [])) for cell in json.loads(
                (ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8")
            )["cells"]
        ))
        self.assertIn("RATE_LIMIT_ERRORS = {6, 9, 429}", module)
        self.assertIn("self.rate_limited = True", module)

    def test_notebook_exports_a_full_calibration_audit_outside_sqlite(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        output = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        module = embedded_source("VK_MONITOR_SOURCE")
        prompt = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("audit_post=record_post_audit", cycle)
        self.assertIn("audit_source_sample=record_source_audit", cycle)
        self.assertIn("triage-audit.json", output)
        self.assertIn('"deterministic_prefilter"', cycle)
        self.assertIn("source_samples", output)
        self.assertIn("audit_post", module)
        self.assertIn("audit_source_sample", module)
        self.assertIn("первых переселенцев Калининградской области", prompt)
        self.assertIn("triage_audit_file", output)

    def test_embedded_modules_are_executed_and_export_runtime_api(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        source = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-embedded-sources"))
        namespace = {"__name__": "__main__"}
        exec(compile(source, "rkb-embedded-sources", "exec"), namespace)
        for name in ("Portfolio", "VKReader", "run_preview_cycle", "collect_wall"):
            self.assertIn(name, namespace)
        self.assertIn("vk_monitor", __import__("sys").modules)
        self.assertIn("comment_quality", __import__("sys").modules)

    def test_notebook_optional_vision_is_gated_and_non_fatal(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn("opencode/mimo-v2.6-flash-free", runtime)
        self.assertIn("opencode/nemotron-3.5-super-vl-free", runtime)
        self.assertIn('command.extend(["--file", str(Path(file_path).resolve())])', runtime)
        self.assertIn("run_opencode_visual_triage(", cycle)
        self.assertIn("should_request_visual_review(post, result)", cycle)
        self.assertIn('config.get("visual_review_posts_per_run", 2)', cycle)
        self.assertIn("def should_request_visual_review(", module)
        self.assertIn('len(re.sub(r"\\s+", " ", text).strip()) < 80', module)
        self.assertIn('attachment.get("type") != "photo"', module)
        self.assertIn('if not visible_text:', module)
        self.assertIn('"media_only_without_textual_anchor"', module)
        self.assertIn("TriageUnavailable", runtime)
        self.assertIn("VisionUnavailable", runtime)
        self.assertIn("visual_reviews_unavailable", cycle)

    def test_visual_model_output_needs_high_confidence_specific_anchor(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        runtime = "".join(next(cell["source"] for cell in json.loads(
            (ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8")
        )["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("def accept_visual_triage_refinement(", module)
        self.assertIn("accept_visual_triage_refinement(initial_triage, refined)", runtime)
        self.assertIn('refined.get("visual_anchor_confidence") != "high"', module)
        self.assertIn('not anchor.strip()', module)
        self.assertIn('refined.get("media_unverified") is not False', module)
        self.assertIn('refined.get("decision") == "keep" and not high_confidence_comment_candidate(refined)', module)

    def test_notebook_audit_contains_repost_origin_and_full_effective_text(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn('"effective_text_with_reposts": _candidate_text_with_reposts(post)', cycle)
        self.assertIn('"copy_history": _copy_history_context(post)', cycle)
        self.assertIn('"copy_history": _copy_history_context(post)', runtime)
        self.assertIn("reposted_textual_context", module)
        self.assertIn("profile_sample_last_relation", module)

    def test_notebook_exports_partial_results_after_opencode_provider_quota(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        module = embedded_source("VK_MONITOR_SOURCE")
        output = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        self.assertIn("provider.free-limit", runtime)
        self.assertIn("retryAfterMs", runtime)
        self.assertIn("TriageUnavailable", module)
        self.assertIn('status = "partial" if stop_reason or metrics["errors"] else "complete"', module)
        self.assertIn("preview-outbox.json", output)
        self.assertIn("run-receipt.json", output)

    def test_notebook_crawler_has_fixed_batch_limits_and_uses_small_public_lists(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn('config.get("wall_sources_per_run", 28)', cycle)
        self.assertIn('config.get("discovered_sources_per_run", 10)', cycle)
        self.assertIn('config.get("posts_per_source_per_run", 1)', cycle)
        self.assertIn('"members"', module)
        self.assertIn('"followers"', module)
        self.assertIn('"friends"', module)
        self.assertIn('"subscriptions"', module)
        self.assertIn('relations = ["members"]', module)
        self.assertIn("count=25", module)

    def test_notebook_does_not_fetch_private_github_sources_at_runtime(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertNotIn("raw.githubusercontent.com", cells)
        self.assertNotIn("urllib.request.urlopen", cells)



class RKBScreeningNotebookWiringTests(unittest.TestCase):
    def test_notebook_embeds_exact_rkb_screening_module(self):
        expected = (ROOT / "prototype/rkb_screening.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("RKB_SCREENING_SOURCE"), expected)

    def test_sync_monitor_binds_async_rkb_reader_to_one_persistent_loop(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("from rkb_screening import (", runtime)
        self.assertIn("AsyncSearchBridge()", runtime)
        self.assertIn("bridge.run(initialize(), timeout_seconds=120.0)", runtime)
        self.assertIn("bridge.run(async_search(query)", runtime)
        self.assertIn("bridge.run(close_runtime(), timeout_seconds=10.0)", runtime)
        self.assertIn("RKB_LOCAL_SEARCH = None", runtime)

    def test_first_triage_plans_queries_without_claiming_search_results(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn('"rkb_queries"', runtime)
        self.assertIn("run_opencode_rkb_screening", runtime)
        self.assertIn("local_rkb_reader_not_bound", runtime)
        self.assertIn("validate_assessment", runtime)
        self.assertIn('if triage.get("social_fit") == "intrusive"', runtime)
        self.assertIn('refined["social_fit"] = initial_triage["social_fit"]', runtime)

    def test_rkb_screen_runs_after_optional_visual_refinement(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        self.assertIn('result["rkb_screening"] = run_opencode_rkb_screening(post, result)', cycle)
        self.assertIn('refined["rkb_queries"] = list(result.get("rkb_queries") or [])', cycle)


if __name__ == "__main__":
    unittest.main()
,)
        self.assertNotIn("000b985b1cd88992c7b9e3d59a04d4dcade944d5", embedded)
        self.assertIn('"summarize_opencode_model_usage"', embedded)
        self.assertIn('"opencode_model_usage": model_usage', cycle)
        self.assertIn('"opencode_model_usage_summary": summarize_opencode_model_usage(model_usage)', cycle)

    def test_notebook_embeds_exact_editor_guard_source(self):
        expected = (ROOT / "prototype/comment_quality.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("COMMENT_QUALITY_SOURCE"), expected)

    def test_notebook_embeds_exact_vk_monitor_source(self):
        expected = (ROOT / "prototype/vk_monitor.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("VK_MONITOR_SOURCE"), expected)

    def test_kernel_metadata_template_uses_matching_id_slug_and_title(self):
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], metadata["slug"])
        self.assertEqual(metadata["slug"], metadata["title"])
        self.assertEqual(metadata["slug"], "rkb-vk-comments-monitor")

    def test_notebook_uses_only_the_dedicated_rkb_comments_session(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('secret_payload.get("VK_USER_TOKEN_RKB_COMMENTS")', cells)
        self.assertNotIn("VK_SERVICE_TOKEN", cells)
        self.assertNotIn('secret_payload.get("VK_USER_TOKEN")', cells)

    def test_notebook_seeds_multiple_sources_from_guide_registry_without_fixed_channel(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertIn('config.get("sources", [])', cells)
        self.assertIn("source_origin=\"guide_registry\"", cells)
        self.assertIn('source_kind=str(source_spec.get("source_kind")', cells)
        self.assertIn("wall_sources_per_run", cells)
        self.assertIn("users.getSubscriptions", embedded_source("VK_MONITOR_SOURCE"))
        self.assertIn("friends.get", embedded_source("VK_MONITOR_SOURCE"))
        self.assertNotIn("eto_koenig", cells)
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], "rkb-vk-comments-monitor")

    def test_opencode_v2_is_installed_clean_and_runs_inside_kaggle(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn("https://opencode.ai/v2/install", cells)
        self.assertIn('OPENCODE_HOME = Path("/kaggle/working/opencode-clean-home")', cells)
        self.assertIn('"HOME": str(OPENCODE_HOME)', cells)
        self.assertIn('["bash", "-c", "curl -fsSL https://opencode.ai/v2/install | bash"]', cells)
        self.assertNotIn('secret_payload.get("OPENCODE_API_KEY")', cells)
        self.assertNotIn('os.environ["OPENCODE_API_KEY"]', cells)
        self.assertNotIn("UserSecretsClient", cells)
        self.assertIn('OPENCODE_BIN, "--version"', cells)
        self.assertIn('OPENCODE_VERSION.removeprefix("opencode v")', cells)
        self.assertIn('"opencode_runtime": "kaggle"', cells)
        self.assertIn('OPENCODE_BIN, "run", "--standalone"', cells)
        self.assertNotIn("DEV COVEER", cells.upper())

    def test_wall_text_is_persisted_only_after_both_filters(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        start = module.index("def collect_wall(")
        end = module.index("\ndef run_preview_cycle(", start)
        source = module[start:end]
        self.assertLess(source.index("deterministic_post_prefilter("), source.index("triage_post("))
        self.assertLess(source.index("triage_post("), source.index("store.save_wall_page("))
        self.assertIn("high_confidence_comment_candidate(triage)", source)
        self.assertIn('store.mark_scanned(owner, post_id, published_at, "maybe")', source)
        self.assertNotIn("store.save_wall_page(owner, items)", source)
        self.assertIn("scan_marks", module)

    def test_opencode_v2_notebook_records_only_shortlist_outputs(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('"shortlisted_posts_saved"', module)
        self.assertIn('"opencode_assessed"', module)
        self.assertIn('"opencode_cli_version"', cells)
        self.assertIn("historical_anchor", cells)
        self.assertIn("commentability", cells)
        self.assertIn("social_fit", cells)
        self.assertIn("social_fit_reason", cells)
        self.assertIn("срочная помощь", cells) 
        self.assertIn("maybe", cells)

    def test_vk_reader_has_conservative_pacing_and_stops_on_rate_limit(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn("request_delay_range=(2.0, 4.5)", "\n".join(
            "".join(cell.get("source", [])) for cell in json.loads(
                (ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8")
            )["cells"]
        ))
        self.assertIn("RATE_LIMIT_ERRORS = {6, 9, 429}", module)
        self.assertIn("self.rate_limited = True", module)

    def test_notebook_exports_a_full_calibration_audit_outside_sqlite(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        output = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        module = embedded_source("VK_MONITOR_SOURCE")
        prompt = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("audit_post=record_post_audit", cycle)
        self.assertIn("audit_source_sample=record_source_audit", cycle)
        self.assertIn("triage-audit.json", output)
        self.assertIn('"deterministic_prefilter"', cycle)
        self.assertIn("source_samples", output)
        self.assertIn("audit_post", module)
        self.assertIn("audit_source_sample", module)
        self.assertIn("первых переселенцев Калининградской области", prompt)
        self.assertIn("triage_audit_file", output)

    def test_embedded_modules_are_executed_and_export_runtime_api(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        source = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-embedded-sources"))
        namespace = {"__name__": "__main__"}
        exec(compile(source, "rkb-embedded-sources", "exec"), namespace)
        for name in ("Portfolio", "VKReader", "run_preview_cycle", "collect_wall"):
            self.assertIn(name, namespace)
        self.assertIn("vk_monitor", __import__("sys").modules)
        self.assertIn("comment_quality", __import__("sys").modules)

    def test_notebook_optional_vision_is_gated_and_non_fatal(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn("opencode/mimo-v2.6-flash-free", runtime)
        self.assertIn("opencode/nemotron-3.5-super-vl-free", runtime)
        self.assertIn('command.extend(["--file", str(Path(file_path).resolve())])', runtime)
        self.assertIn("run_opencode_visual_triage(", cycle)
        self.assertIn("should_request_visual_review(post, result)", cycle)
        self.assertIn('config.get("visual_review_posts_per_run", 2)', cycle)
        self.assertIn("def should_request_visual_review(", module)
        self.assertIn('len(re.sub(r"\\s+", " ", text).strip()) < 80', module)
        self.assertIn('attachment.get("type") != "photo"', module)
        self.assertIn('if not visible_text:', module)
        self.assertIn('"media_only_without_textual_anchor"', module)
        self.assertIn("TriageUnavailable", runtime)
        self.assertIn("VisionUnavailable", runtime)
        self.assertIn("visual_reviews_unavailable", cycle)

    def test_visual_model_output_needs_high_confidence_specific_anchor(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        runtime = "".join(next(cell["source"] for cell in json.loads(
            (ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8")
        )["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("def accept_visual_triage_refinement(", module)
        self.assertIn("accept_visual_triage_refinement(initial_triage, refined)", runtime)
        self.assertIn('refined.get("visual_anchor_confidence") != "high"', module)
        self.assertIn('not anchor.strip()', module)
        self.assertIn('refined.get("media_unverified") is not False', module)
        self.assertIn('refined.get("decision") == "keep" and not high_confidence_comment_candidate(refined)', module)

    def test_notebook_audit_contains_repost_origin_and_full_effective_text(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn('"effective_text_with_reposts": _candidate_text_with_reposts(post)', cycle)
        self.assertIn('"copy_history": _copy_history_context(post)', cycle)
        self.assertIn('"copy_history": _copy_history_context(post)', runtime)
        self.assertIn("reposted_textual_context", module)
        self.assertIn("profile_sample_last_relation", module)

    def test_notebook_exports_partial_results_after_opencode_provider_quota(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        module = embedded_source("VK_MONITOR_SOURCE")
        output = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        self.assertIn("provider.free-limit", runtime)
        self.assertIn("retryAfterMs", runtime)
        self.assertIn("TriageUnavailable", module)
        self.assertIn('status = "partial" if stop_reason or metrics["errors"] else "complete"', module)
        self.assertIn("preview-outbox.json", output)
        self.assertIn("run-receipt.json", output)

    def test_notebook_crawler_has_fixed_batch_limits_and_uses_small_public_lists(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn('config.get("wall_sources_per_run", 28)', cycle)
        self.assertIn('config.get("discovered_sources_per_run", 10)', cycle)
        self.assertIn('config.get("posts_per_source_per_run", 1)', cycle)
        self.assertIn('"members"', module)
        self.assertIn('"followers"', module)
        self.assertIn('"friends"', module)
        self.assertIn('"subscriptions"', module)
        self.assertIn('relations = ["members"]', module)
        self.assertIn("count=25", module)

    def test_notebook_does_not_fetch_private_github_sources_at_runtime(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertNotIn("raw.githubusercontent.com", cells)
        self.assertNotIn("urllib.request.urlopen", cells)



class RKBScreeningNotebookWiringTests(unittest.TestCase):
    def test_notebook_embeds_exact_rkb_screening_module(self):
        expected = (ROOT / "prototype/rkb_screening.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("RKB_SCREENING_SOURCE"), expected)

    def test_sync_monitor_binds_async_rkb_reader_to_one_persistent_loop(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("from rkb_screening import (", runtime)
        self.assertIn("AsyncSearchBridge()", runtime)
        self.assertIn("bridge.run(initialize(), timeout_seconds=120.0)", runtime)
        self.assertIn("bridge.run(async_search(query)", runtime)
        self.assertIn("bridge.run(close_runtime(), timeout_seconds=10.0)", runtime)
        self.assertIn("RKB_LOCAL_SEARCH = None", runtime)

    def test_first_triage_plans_queries_without_claiming_search_results(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn('"rkb_queries"', runtime)
        self.assertIn("run_opencode_rkb_screening", runtime)
        self.assertIn("local_rkb_reader_not_bound", runtime)
        self.assertIn("validate_assessment", runtime)
        self.assertIn('if triage.get("social_fit") == "intrusive"', runtime)
        self.assertIn('refined["social_fit"] = initial_triage["social_fit"]', runtime)

    def test_rkb_screen_runs_after_optional_visual_refinement(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        self.assertIn('result["rkb_screening"] = run_opencode_rkb_screening(post, result)', cycle)
        self.assertIn('refined["rkb_queries"] = list(result.get("rkb_queries") or [])', cycle)


if __name__ == "__main__":
    unittest.main()
)
        expected = (ROOT / "prototype/comment_quality.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("COMMENT_QUALITY_SOURCE"), expected)

    def test_notebook_embeds_exact_vk_monitor_source(self):
        expected = (ROOT / "prototype/vk_monitor.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("VK_MONITOR_SOURCE"), expected)

    def test_kernel_metadata_template_uses_matching_id_slug_and_title(self):
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], metadata["slug"])
        self.assertEqual(metadata["slug"], metadata["title"])
        self.assertEqual(metadata["slug"], "rkb-vk-comments-monitor")

    def test_notebook_uses_only_the_dedicated_rkb_comments_session(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('secret_payload.get("VK_USER_TOKEN_RKB_COMMENTS")', cells)
        self.assertNotIn("VK_SERVICE_TOKEN", cells)
        self.assertNotIn('secret_payload.get("VK_USER_TOKEN")', cells)

    def test_notebook_seeds_multiple_sources_from_guide_registry_without_fixed_channel(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertIn('config.get("sources", [])', cells)
        self.assertIn("source_origin=\"guide_registry\"", cells)
        self.assertIn('source_kind=str(source_spec.get("source_kind")', cells)
        self.assertIn("wall_sources_per_run", cells)
        self.assertIn("users.getSubscriptions", embedded_source("VK_MONITOR_SOURCE"))
        self.assertIn("friends.get", embedded_source("VK_MONITOR_SOURCE"))
        self.assertNotIn("eto_koenig", cells)
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], "rkb-vk-comments-monitor")

    def test_opencode_v2_is_installed_clean_and_runs_inside_kaggle(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn("https://opencode.ai/v2/install", cells)
        self.assertIn('OPENCODE_HOME = Path("/kaggle/working/opencode-clean-home")', cells)
        self.assertIn('"HOME": str(OPENCODE_HOME)', cells)
        self.assertIn('["bash", "-c", "curl -fsSL https://opencode.ai/v2/install | bash"]', cells)
        self.assertNotIn('secret_payload.get("OPENCODE_API_KEY")', cells)
        self.assertNotIn('os.environ["OPENCODE_API_KEY"]', cells)
        self.assertNotIn("UserSecretsClient", cells)
        self.assertIn('OPENCODE_BIN, "--version"', cells)
        self.assertIn('OPENCODE_VERSION.removeprefix("opencode v")', cells)
        self.assertIn('"opencode_runtime": "kaggle"', cells)
        self.assertIn('OPENCODE_BIN, "run", "--standalone"', cells)
        self.assertNotIn("DEV COVEER", cells.upper())

    def test_wall_text_is_persisted_only_after_both_filters(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        start = module.index("def collect_wall(")
        end = module.index("\ndef run_preview_cycle(", start)
        source = module[start:end]
        self.assertLess(source.index("deterministic_post_prefilter("), source.index("triage_post("))
        self.assertLess(source.index("triage_post("), source.index("store.save_wall_page("))
        self.assertIn("high_confidence_comment_candidate(triage)", source)
        self.assertIn('store.mark_scanned(owner, post_id, published_at, "maybe")', source)
        self.assertNotIn("store.save_wall_page(owner, items)", source)
        self.assertIn("scan_marks", module)

    def test_opencode_v2_notebook_records_only_shortlist_outputs(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('"shortlisted_posts_saved"', module)
        self.assertIn('"opencode_assessed"', module)
        self.assertIn('"opencode_cli_version"', cells)
        self.assertIn("historical_anchor", cells)
        self.assertIn("commentability", cells)
        self.assertIn("social_fit", cells)
        self.assertIn("social_fit_reason", cells)
        self.assertIn("срочная помощь", cells) 
        self.assertIn("maybe", cells)

    def test_vk_reader_has_conservative_pacing_and_stops_on_rate_limit(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn("request_delay_range=(2.0, 4.5)", "\n".join(
            "".join(cell.get("source", [])) for cell in json.loads(
                (ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8")
            )["cells"]
        ))
        self.assertIn("RATE_LIMIT_ERRORS = {6, 9, 429}", module)
        self.assertIn("self.rate_limited = True", module)

    def test_notebook_exports_a_full_calibration_audit_outside_sqlite(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        output = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        module = embedded_source("VK_MONITOR_SOURCE")
        prompt = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("audit_post=record_post_audit", cycle)
        self.assertIn("audit_source_sample=record_source_audit", cycle)
        self.assertIn("triage-audit.json", output)
        self.assertIn('"deterministic_prefilter"', cycle)
        self.assertIn("source_samples", output)
        self.assertIn("audit_post", module)
        self.assertIn("audit_source_sample", module)
        self.assertIn("первых переселенцев Калининградской области", prompt)
        self.assertIn("triage_audit_file", output)

    def test_embedded_modules_are_executed_and_export_runtime_api(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        source = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-embedded-sources"))
        namespace = {"__name__": "__main__"}
        exec(compile(source, "rkb-embedded-sources", "exec"), namespace)
        for name in ("Portfolio", "VKReader", "run_preview_cycle", "collect_wall"):
            self.assertIn(name, namespace)
        self.assertIn("vk_monitor", __import__("sys").modules)
        self.assertIn("comment_quality", __import__("sys").modules)

    def test_notebook_optional_vision_is_gated_and_non_fatal(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn("opencode/mimo-v2.6-flash-free", runtime)
        self.assertIn("opencode/nemotron-3.5-super-vl-free", runtime)
        self.assertIn('command.extend(["--file", str(Path(file_path).resolve())])', runtime)
        self.assertIn("run_opencode_visual_triage(", cycle)
        self.assertIn("should_request_visual_review(post, result)", cycle)
        self.assertIn('config.get("visual_review_posts_per_run", 2)', cycle)
        self.assertIn("def should_request_visual_review(", module)
        self.assertIn('len(re.sub(r"\\s+", " ", text).strip()) < 80', module)
        self.assertIn('attachment.get("type") != "photo"', module)
        self.assertIn('if not visible_text:', module)
        self.assertIn('"media_only_without_textual_anchor"', module)
        self.assertIn("TriageUnavailable", runtime)
        self.assertIn("VisionUnavailable", runtime)
        self.assertIn("visual_reviews_unavailable", cycle)

    def test_visual_model_output_needs_high_confidence_specific_anchor(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        runtime = "".join(next(cell["source"] for cell in json.loads(
            (ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8")
        )["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("def accept_visual_triage_refinement(", module)
        self.assertIn("accept_visual_triage_refinement(initial_triage, refined)", runtime)
        self.assertIn('refined.get("visual_anchor_confidence") != "high"', module)
        self.assertIn('not anchor.strip()', module)
        self.assertIn('refined.get("media_unverified") is not False', module)
        self.assertIn('refined.get("decision") == "keep" and not high_confidence_comment_candidate(refined)', module)

    def test_notebook_audit_contains_repost_origin_and_full_effective_text(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn('"effective_text_with_reposts": _candidate_text_with_reposts(post)', cycle)
        self.assertIn('"copy_history": _copy_history_context(post)', cycle)
        self.assertIn('"copy_history": _copy_history_context(post)', runtime)
        self.assertIn("reposted_textual_context", module)
        self.assertIn("profile_sample_last_relation", module)

    def test_notebook_exports_partial_results_after_opencode_provider_quota(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        module = embedded_source("VK_MONITOR_SOURCE")
        output = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        self.assertIn("provider.free-limit", runtime)
        self.assertIn("retryAfterMs", runtime)
        self.assertIn("TriageUnavailable", module)
        self.assertIn('status = "partial" if stop_reason or metrics["errors"] else "complete"', module)
        self.assertIn("preview-outbox.json", output)
        self.assertIn("run-receipt.json", output)

    def test_notebook_crawler_has_fixed_batch_limits_and_uses_small_public_lists(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn('config.get("wall_sources_per_run", 28)', cycle)
        self.assertIn('config.get("discovered_sources_per_run", 10)', cycle)
        self.assertIn('config.get("posts_per_source_per_run", 1)', cycle)
        self.assertIn('"members"', module)
        self.assertIn('"followers"', module)
        self.assertIn('"friends"', module)
        self.assertIn('"subscriptions"', module)
        self.assertIn('relations = ["members"]', module)
        self.assertIn("count=25", module)

    def test_notebook_does_not_fetch_private_github_sources_at_runtime(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertNotIn("raw.githubusercontent.com", cells)
        self.assertNotIn("urllib.request.urlopen", cells)



class RKBScreeningNotebookWiringTests(unittest.TestCase):
    def test_notebook_embeds_exact_rkb_screening_module(self):
        expected = (ROOT / "prototype/rkb_screening.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("RKB_SCREENING_SOURCE"), expected)

    def test_sync_monitor_binds_async_rkb_reader_to_one_persistent_loop(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("from rkb_screening import (", runtime)
        self.assertIn("AsyncSearchBridge()", runtime)
        self.assertIn("bridge.run(initialize(), timeout_seconds=120.0)", runtime)
        self.assertIn("bridge.run(async_search(query)", runtime)
        self.assertIn("bridge.run(close_runtime(), timeout_seconds=10.0)", runtime)
        self.assertIn("RKB_LOCAL_SEARCH = None", runtime)

    def test_first_triage_plans_queries_without_claiming_search_results(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn('"rkb_queries"', runtime)
        self.assertIn("run_opencode_rkb_screening", runtime)
        self.assertIn("local_rkb_reader_not_bound", runtime)
        self.assertIn("validate_assessment", runtime)
        self.assertIn('if triage.get("social_fit") == "intrusive"', runtime)
        self.assertIn('refined["social_fit"] = initial_triage["social_fit"]', runtime)

    def test_rkb_screen_runs_after_optional_visual_refinement(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        self.assertIn('result["rkb_screening"] = run_opencode_rkb_screening(post, result)', cycle)
        self.assertIn('refined["rkb_queries"] = list(result.get("rkb_queries") or [])', cycle)


if __name__ == "__main__":
    unittest.main()
,)
        self.assertNotIn("000b985b1cd88992c7b9e3d59a04d4dcade944d5", embedded)
        self.assertIn('"summarize_opencode_model_usage"', embedded)
        self.assertIn('"opencode_model_usage": model_usage', cycle)
        self.assertIn('"opencode_model_usage_summary": summarize_opencode_model_usage(model_usage)', cycle)

    def test_notebook_embeds_exact_editor_guard_source(self):
        expected = (ROOT / "prototype/comment_quality.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("COMMENT_QUALITY_SOURCE"), expected)

    def test_notebook_embeds_exact_vk_monitor_source(self):
        expected = (ROOT / "prototype/vk_monitor.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("VK_MONITOR_SOURCE"), expected)

    def test_kernel_metadata_template_uses_matching_id_slug_and_title(self):
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], metadata["slug"])
        self.assertEqual(metadata["slug"], metadata["title"])
        self.assertEqual(metadata["slug"], "rkb-vk-comments-monitor")

    def test_notebook_uses_only_the_dedicated_rkb_comments_session(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('secret_payload.get("VK_USER_TOKEN_RKB_COMMENTS")', cells)
        self.assertNotIn("VK_SERVICE_TOKEN", cells)
        self.assertNotIn('secret_payload.get("VK_USER_TOKEN")', cells)

    def test_notebook_seeds_multiple_sources_from_guide_registry_without_fixed_channel(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertIn('config.get("sources", [])', cells)
        self.assertIn("source_origin=\"guide_registry\"", cells)
        self.assertIn('source_kind=str(source_spec.get("source_kind")', cells)
        self.assertIn("wall_sources_per_run", cells)
        self.assertIn("users.getSubscriptions", embedded_source("VK_MONITOR_SOURCE"))
        self.assertIn("friends.get", embedded_source("VK_MONITOR_SOURCE"))
        self.assertNotIn("eto_koenig", cells)
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], "rkb-vk-comments-monitor")

    def test_opencode_v2_is_installed_clean_and_runs_inside_kaggle(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn("https://opencode.ai/v2/install", cells)
        self.assertIn('OPENCODE_HOME = Path("/kaggle/working/opencode-clean-home")', cells)
        self.assertIn('"HOME": str(OPENCODE_HOME)', cells)
        self.assertIn('["bash", "-c", "curl -fsSL https://opencode.ai/v2/install | bash"]', cells)
        self.assertNotIn('secret_payload.get("OPENCODE_API_KEY")', cells)
        self.assertNotIn('os.environ["OPENCODE_API_KEY"]', cells)
        self.assertNotIn("UserSecretsClient", cells)
        self.assertIn('OPENCODE_BIN, "--version"', cells)
        self.assertIn('OPENCODE_VERSION.removeprefix("opencode v")', cells)
        self.assertIn('"opencode_runtime": "kaggle"', cells)
        self.assertIn('OPENCODE_BIN, "run", "--standalone"', cells)
        self.assertNotIn("DEV COVEER", cells.upper())

    def test_wall_text_is_persisted_only_after_both_filters(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        start = module.index("def collect_wall(")
        end = module.index("\ndef run_preview_cycle(", start)
        source = module[start:end]
        self.assertLess(source.index("deterministic_post_prefilter("), source.index("triage_post("))
        self.assertLess(source.index("triage_post("), source.index("store.save_wall_page("))
        self.assertIn("high_confidence_comment_candidate(triage)", source)
        self.assertIn('store.mark_scanned(owner, post_id, published_at, "maybe")', source)
        self.assertNotIn("store.save_wall_page(owner, items)", source)
        self.assertIn("scan_marks", module)

    def test_opencode_v2_notebook_records_only_shortlist_outputs(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('"shortlisted_posts_saved"', module)
        self.assertIn('"opencode_assessed"', module)
        self.assertIn('"opencode_cli_version"', cells)
        self.assertIn("historical_anchor", cells)
        self.assertIn("commentability", cells)
        self.assertIn("social_fit", cells)
        self.assertIn("social_fit_reason", cells)
        self.assertIn("срочная помощь", cells) 
        self.assertIn("maybe", cells)

    def test_vk_reader_has_conservative_pacing_and_stops_on_rate_limit(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn("request_delay_range=(2.0, 4.5)", "\n".join(
            "".join(cell.get("source", [])) for cell in json.loads(
                (ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8")
            )["cells"]
        ))
        self.assertIn("RATE_LIMIT_ERRORS = {6, 9, 429}", module)
        self.assertIn("self.rate_limited = True", module)

    def test_notebook_exports_a_full_calibration_audit_outside_sqlite(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        output = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        module = embedded_source("VK_MONITOR_SOURCE")
        prompt = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("audit_post=record_post_audit", cycle)
        self.assertIn("audit_source_sample=record_source_audit", cycle)
        self.assertIn("triage-audit.json", output)
        self.assertIn('"deterministic_prefilter"', cycle)
        self.assertIn("source_samples", output)
        self.assertIn("audit_post", module)
        self.assertIn("audit_source_sample", module)
        self.assertIn("первых переселенцев Калининградской области", prompt)
        self.assertIn("triage_audit_file", output)

    def test_embedded_modules_are_executed_and_export_runtime_api(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        source = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-embedded-sources"))
        namespace = {"__name__": "__main__"}
        exec(compile(source, "rkb-embedded-sources", "exec"), namespace)
        for name in ("Portfolio", "VKReader", "run_preview_cycle", "collect_wall"):
            self.assertIn(name, namespace)
        self.assertIn("vk_monitor", __import__("sys").modules)
        self.assertIn("comment_quality", __import__("sys").modules)

    def test_notebook_optional_vision_is_gated_and_non_fatal(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn("opencode/mimo-v2.6-flash-free", runtime)
        self.assertIn("opencode/nemotron-3.5-super-vl-free", runtime)
        self.assertIn('command.extend(["--file", str(Path(file_path).resolve())])', runtime)
        self.assertIn("run_opencode_visual_triage(", cycle)
        self.assertIn("should_request_visual_review(post, result)", cycle)
        self.assertIn('config.get("visual_review_posts_per_run", 2)', cycle)
        self.assertIn("def should_request_visual_review(", module)
        self.assertIn('len(re.sub(r"\\s+", " ", text).strip()) < 80', module)
        self.assertIn('attachment.get("type") != "photo"', module)
        self.assertIn('if not visible_text:', module)
        self.assertIn('"media_only_without_textual_anchor"', module)
        self.assertIn("TriageUnavailable", runtime)
        self.assertIn("VisionUnavailable", runtime)
        self.assertIn("visual_reviews_unavailable", cycle)

    def test_visual_model_output_needs_high_confidence_specific_anchor(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        runtime = "".join(next(cell["source"] for cell in json.loads(
            (ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8")
        )["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("def accept_visual_triage_refinement(", module)
        self.assertIn("accept_visual_triage_refinement(initial_triage, refined)", runtime)
        self.assertIn('refined.get("visual_anchor_confidence") != "high"', module)
        self.assertIn('not anchor.strip()', module)
        self.assertIn('refined.get("media_unverified") is not False', module)
        self.assertIn('refined.get("decision") == "keep" and not high_confidence_comment_candidate(refined)', module)

    def test_notebook_audit_contains_repost_origin_and_full_effective_text(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn('"effective_text_with_reposts": _candidate_text_with_reposts(post)', cycle)
        self.assertIn('"copy_history": _copy_history_context(post)', cycle)
        self.assertIn('"copy_history": _copy_history_context(post)', runtime)
        self.assertIn("reposted_textual_context", module)
        self.assertIn("profile_sample_last_relation", module)

    def test_notebook_exports_partial_results_after_opencode_provider_quota(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        module = embedded_source("VK_MONITOR_SOURCE")
        output = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        self.assertIn("provider.free-limit", runtime)
        self.assertIn("retryAfterMs", runtime)
        self.assertIn("TriageUnavailable", module)
        self.assertIn('status = "partial" if stop_reason or metrics["errors"] else "complete"', module)
        self.assertIn("preview-outbox.json", output)
        self.assertIn("run-receipt.json", output)

    def test_notebook_crawler_has_fixed_batch_limits_and_uses_small_public_lists(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn('config.get("wall_sources_per_run", 28)', cycle)
        self.assertIn('config.get("discovered_sources_per_run", 10)', cycle)
        self.assertIn('config.get("posts_per_source_per_run", 1)', cycle)
        self.assertIn('"members"', module)
        self.assertIn('"followers"', module)
        self.assertIn('"friends"', module)
        self.assertIn('"subscriptions"', module)
        self.assertIn('relations = ["members"]', module)
        self.assertIn("count=25", module)

    def test_notebook_does_not_fetch_private_github_sources_at_runtime(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertNotIn("raw.githubusercontent.com", cells)
        self.assertNotIn("urllib.request.urlopen", cells)



class RKBScreeningNotebookWiringTests(unittest.TestCase):
    def test_notebook_embeds_exact_rkb_screening_module(self):
        expected = (ROOT / "prototype/rkb_screening.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("RKB_SCREENING_SOURCE"), expected)

    def test_sync_monitor_binds_async_rkb_reader_to_one_persistent_loop(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("from rkb_screening import (", runtime)
        self.assertIn("AsyncSearchBridge()", runtime)
        self.assertIn("bridge.run(initialize(), timeout_seconds=120.0)", runtime)
        self.assertIn("bridge.run(async_search(query)", runtime)
        self.assertIn("bridge.run(close_runtime(), timeout_seconds=10.0)", runtime)
        self.assertIn("RKB_LOCAL_SEARCH = None", runtime)

    def test_first_triage_plans_queries_without_claiming_search_results(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn('"rkb_queries"', runtime)
        self.assertIn("run_opencode_rkb_screening", runtime)
        self.assertIn("local_rkb_reader_not_bound", runtime)
        self.assertIn("validate_assessment", runtime)
        self.assertIn('if triage.get("social_fit") == "intrusive"', runtime)
        self.assertIn('refined["social_fit"] = initial_triage["social_fit"]', runtime)

    def test_rkb_screen_runs_after_optional_visual_refinement(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        self.assertIn('result["rkb_screening"] = run_opencode_rkb_screening(post, result)', cycle)
        self.assertIn('refined["rkb_queries"] = list(result.get("rkb_queries") or [])', cycle)


if __name__ == "__main__":
    unittest.main()
)
        expected = (ROOT / "prototype/comment_quality.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("COMMENT_QUALITY_SOURCE"), expected)

    def test_notebook_embeds_exact_vk_monitor_source(self):
        expected = (ROOT / "prototype/vk_monitor.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("VK_MONITOR_SOURCE"), expected)

    def test_kernel_metadata_template_uses_matching_id_slug_and_title(self):
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], metadata["slug"])
        self.assertEqual(metadata["slug"], metadata["title"])
        self.assertEqual(metadata["slug"], "rkb-vk-comments-monitor")

    def test_notebook_uses_only_the_dedicated_rkb_comments_session(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('secret_payload.get("VK_USER_TOKEN_RKB_COMMENTS")', cells)
        self.assertNotIn("VK_SERVICE_TOKEN", cells)
        self.assertNotIn('secret_payload.get("VK_USER_TOKEN")', cells)

    def test_notebook_seeds_multiple_sources_from_guide_registry_without_fixed_channel(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertIn('config.get("sources", [])', cells)
        self.assertIn("source_origin=\"guide_registry\"", cells)
        self.assertIn('source_kind=str(source_spec.get("source_kind")', cells)
        self.assertIn("wall_sources_per_run", cells)
        self.assertIn("users.getSubscriptions", embedded_source("VK_MONITOR_SOURCE"))
        self.assertIn("friends.get", embedded_source("VK_MONITOR_SOURCE"))
        self.assertNotIn("eto_koenig", cells)
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], "rkb-vk-comments-monitor")

    def test_opencode_v2_is_installed_clean_and_runs_inside_kaggle(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn("https://opencode.ai/v2/install", cells)
        self.assertIn('OPENCODE_HOME = Path("/kaggle/working/opencode-clean-home")', cells)
        self.assertIn('"HOME": str(OPENCODE_HOME)', cells)
        self.assertIn('["bash", "-c", "curl -fsSL https://opencode.ai/v2/install | bash"]', cells)
        self.assertNotIn('secret_payload.get("OPENCODE_API_KEY")', cells)
        self.assertNotIn('os.environ["OPENCODE_API_KEY"]', cells)
        self.assertNotIn("UserSecretsClient", cells)
        self.assertIn('OPENCODE_BIN, "--version"', cells)
        self.assertIn('OPENCODE_VERSION.removeprefix("opencode v")', cells)
        self.assertIn('"opencode_runtime": "kaggle"', cells)
        self.assertIn('OPENCODE_BIN, "run", "--standalone"', cells)
        self.assertNotIn("DEV COVEER", cells.upper())

    def test_wall_text_is_persisted_only_after_both_filters(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        start = module.index("def collect_wall(")
        end = module.index("\ndef run_preview_cycle(", start)
        source = module[start:end]
        self.assertLess(source.index("deterministic_post_prefilter("), source.index("triage_post("))
        self.assertLess(source.index("triage_post("), source.index("store.save_wall_page("))
        self.assertIn("high_confidence_comment_candidate(triage)", source)
        self.assertIn('store.mark_scanned(owner, post_id, published_at, "maybe")', source)
        self.assertNotIn("store.save_wall_page(owner, items)", source)
        self.assertIn("scan_marks", module)

    def test_opencode_v2_notebook_records_only_shortlist_outputs(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('"shortlisted_posts_saved"', module)
        self.assertIn('"opencode_assessed"', module)
        self.assertIn('"opencode_cli_version"', cells)
        self.assertIn("historical_anchor", cells)
        self.assertIn("commentability", cells)
        self.assertIn("social_fit", cells)
        self.assertIn("social_fit_reason", cells)
        self.assertIn("срочная помощь", cells) 
        self.assertIn("maybe", cells)

    def test_vk_reader_has_conservative_pacing_and_stops_on_rate_limit(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn("request_delay_range=(2.0, 4.5)", "\n".join(
            "".join(cell.get("source", [])) for cell in json.loads(
                (ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8")
            )["cells"]
        ))
        self.assertIn("RATE_LIMIT_ERRORS = {6, 9, 429}", module)
        self.assertIn("self.rate_limited = True", module)

    def test_notebook_exports_a_full_calibration_audit_outside_sqlite(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        output = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        module = embedded_source("VK_MONITOR_SOURCE")
        prompt = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("audit_post=record_post_audit", cycle)
        self.assertIn("audit_source_sample=record_source_audit", cycle)
        self.assertIn("triage-audit.json", output)
        self.assertIn('"deterministic_prefilter"', cycle)
        self.assertIn("source_samples", output)
        self.assertIn("audit_post", module)
        self.assertIn("audit_source_sample", module)
        self.assertIn("первых переселенцев Калининградской области", prompt)
        self.assertIn("triage_audit_file", output)

    def test_embedded_modules_are_executed_and_export_runtime_api(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        source = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-embedded-sources"))
        namespace = {"__name__": "__main__"}
        exec(compile(source, "rkb-embedded-sources", "exec"), namespace)
        for name in ("Portfolio", "VKReader", "run_preview_cycle", "collect_wall"):
            self.assertIn(name, namespace)
        self.assertIn("vk_monitor", __import__("sys").modules)
        self.assertIn("comment_quality", __import__("sys").modules)

    def test_notebook_optional_vision_is_gated_and_non_fatal(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn("opencode/mimo-v2.6-flash-free", runtime)
        self.assertIn("opencode/nemotron-3.5-super-vl-free", runtime)
        self.assertIn('command.extend(["--file", str(Path(file_path).resolve())])', runtime)
        self.assertIn("run_opencode_visual_triage(", cycle)
        self.assertIn("should_request_visual_review(post, result)", cycle)
        self.assertIn('config.get("visual_review_posts_per_run", 2)', cycle)
        self.assertIn("def should_request_visual_review(", module)
        self.assertIn('len(re.sub(r"\\s+", " ", text).strip()) < 80', module)
        self.assertIn('attachment.get("type") != "photo"', module)
        self.assertIn('if not visible_text:', module)
        self.assertIn('"media_only_without_textual_anchor"', module)
        self.assertIn("TriageUnavailable", runtime)
        self.assertIn("VisionUnavailable", runtime)
        self.assertIn("visual_reviews_unavailable", cycle)

    def test_visual_model_output_needs_high_confidence_specific_anchor(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        runtime = "".join(next(cell["source"] for cell in json.loads(
            (ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8")
        )["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("def accept_visual_triage_refinement(", module)
        self.assertIn("accept_visual_triage_refinement(initial_triage, refined)", runtime)
        self.assertIn('refined.get("visual_anchor_confidence") != "high"', module)
        self.assertIn('not anchor.strip()', module)
        self.assertIn('refined.get("media_unverified") is not False', module)
        self.assertIn('refined.get("decision") == "keep" and not high_confidence_comment_candidate(refined)', module)

    def test_notebook_audit_contains_repost_origin_and_full_effective_text(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn('"effective_text_with_reposts": _candidate_text_with_reposts(post)', cycle)
        self.assertIn('"copy_history": _copy_history_context(post)', cycle)
        self.assertIn('"copy_history": _copy_history_context(post)', runtime)
        self.assertIn("reposted_textual_context", module)
        self.assertIn("profile_sample_last_relation", module)

    def test_notebook_exports_partial_results_after_opencode_provider_quota(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        module = embedded_source("VK_MONITOR_SOURCE")
        output = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        self.assertIn("provider.free-limit", runtime)
        self.assertIn("retryAfterMs", runtime)
        self.assertIn("TriageUnavailable", module)
        self.assertIn('status = "partial" if stop_reason or metrics["errors"] else "complete"', module)
        self.assertIn("preview-outbox.json", output)
        self.assertIn("run-receipt.json", output)

    def test_notebook_crawler_has_fixed_batch_limits_and_uses_small_public_lists(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn('config.get("wall_sources_per_run", 28)', cycle)
        self.assertIn('config.get("discovered_sources_per_run", 10)', cycle)
        self.assertIn('config.get("posts_per_source_per_run", 1)', cycle)
        self.assertIn('"members"', module)
        self.assertIn('"followers"', module)
        self.assertIn('"friends"', module)
        self.assertIn('"subscriptions"', module)
        self.assertIn('relations = ["members"]', module)
        self.assertIn("count=25", module)

    def test_notebook_does_not_fetch_private_github_sources_at_runtime(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertNotIn("raw.githubusercontent.com", cells)
        self.assertNotIn("urllib.request.urlopen", cells)



class RKBScreeningNotebookWiringTests(unittest.TestCase):
    def test_notebook_embeds_exact_rkb_screening_module(self):
        expected = (ROOT / "prototype/rkb_screening.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("RKB_SCREENING_SOURCE"), expected)

    def test_sync_monitor_binds_async_rkb_reader_to_one_persistent_loop(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("from rkb_screening import (", runtime)
        self.assertIn("AsyncSearchBridge()", runtime)
        self.assertIn("bridge.run(initialize(), timeout_seconds=120.0)", runtime)
        self.assertIn("bridge.run(async_search(query)", runtime)
        self.assertIn("bridge.run(close_runtime(), timeout_seconds=10.0)", runtime)
        self.assertIn("RKB_LOCAL_SEARCH = None", runtime)

    def test_first_triage_plans_queries_without_claiming_search_results(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn('"rkb_queries"', runtime)
        self.assertIn("run_opencode_rkb_screening", runtime)
        self.assertIn("local_rkb_reader_not_bound", runtime)
        self.assertIn("validate_assessment", runtime)
        self.assertIn('if triage.get("social_fit") == "intrusive"', runtime)
        self.assertIn('refined["social_fit"] = initial_triage["social_fit"]', runtime)

    def test_rkb_screen_runs_after_optional_visual_refinement(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        self.assertIn('result["rkb_screening"] = run_opencode_rkb_screening(post, result)', cycle)
        self.assertIn('refined["rkb_queries"] = list(result.get("rkb_queries") or [])', cycle)


if __name__ == "__main__":
    unittest.main()
,)
        self.assertNotIn("000b985b1cd88992c7b9e3d59a04d4dcade944d5", embedded)
        self.assertIn('"summarize_opencode_model_usage"', embedded)
        self.assertIn('"opencode_model_usage": model_usage', cycle)
        self.assertIn('"opencode_model_usage_summary": summarize_opencode_model_usage(model_usage)', cycle)

    def test_notebook_embeds_exact_editor_guard_source(self):
        expected = (ROOT / "prototype/comment_quality.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("COMMENT_QUALITY_SOURCE"), expected)

    def test_notebook_embeds_exact_vk_monitor_source(self):
        expected = (ROOT / "prototype/vk_monitor.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("VK_MONITOR_SOURCE"), expected)

    def test_kernel_metadata_template_uses_matching_id_slug_and_title(self):
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], metadata["slug"])
        self.assertEqual(metadata["slug"], metadata["title"])
        self.assertEqual(metadata["slug"], "rkb-vk-comments-monitor")

    def test_notebook_uses_only_the_dedicated_rkb_comments_session(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('secret_payload.get("VK_USER_TOKEN_RKB_COMMENTS")', cells)
        self.assertNotIn("VK_SERVICE_TOKEN", cells)
        self.assertNotIn('secret_payload.get("VK_USER_TOKEN")', cells)

    def test_notebook_seeds_multiple_sources_from_guide_registry_without_fixed_channel(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertIn('config.get("sources", [])', cells)
        self.assertIn("source_origin=\"guide_registry\"", cells)
        self.assertIn('source_kind=str(source_spec.get("source_kind")', cells)
        self.assertIn("wall_sources_per_run", cells)
        self.assertIn("users.getSubscriptions", embedded_source("VK_MONITOR_SOURCE"))
        self.assertIn("friends.get", embedded_source("VK_MONITOR_SOURCE"))
        self.assertNotIn("eto_koenig", cells)
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], "rkb-vk-comments-monitor")

    def test_opencode_v2_is_installed_clean_and_runs_inside_kaggle(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn("https://opencode.ai/v2/install", cells)
        self.assertIn('OPENCODE_HOME = Path("/kaggle/working/opencode-clean-home")', cells)
        self.assertIn('"HOME": str(OPENCODE_HOME)', cells)
        self.assertIn('["bash", "-c", "curl -fsSL https://opencode.ai/v2/install | bash"]', cells)
        self.assertNotIn('secret_payload.get("OPENCODE_API_KEY")', cells)
        self.assertNotIn('os.environ["OPENCODE_API_KEY"]', cells)
        self.assertNotIn("UserSecretsClient", cells)
        self.assertIn('OPENCODE_BIN, "--version"', cells)
        self.assertIn('OPENCODE_VERSION.removeprefix("opencode v")', cells)
        self.assertIn('"opencode_runtime": "kaggle"', cells)
        self.assertIn('OPENCODE_BIN, "run", "--standalone"', cells)
        self.assertNotIn("DEV COVEER", cells.upper())

    def test_wall_text_is_persisted_only_after_both_filters(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        start = module.index("def collect_wall(")
        end = module.index("\ndef run_preview_cycle(", start)
        source = module[start:end]
        self.assertLess(source.index("deterministic_post_prefilter("), source.index("triage_post("))
        self.assertLess(source.index("triage_post("), source.index("store.save_wall_page("))
        self.assertIn("high_confidence_comment_candidate(triage)", source)
        self.assertIn('store.mark_scanned(owner, post_id, published_at, "maybe")', source)
        self.assertNotIn("store.save_wall_page(owner, items)", source)
        self.assertIn("scan_marks", module)

    def test_opencode_v2_notebook_records_only_shortlist_outputs(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('"shortlisted_posts_saved"', module)
        self.assertIn('"opencode_assessed"', module)
        self.assertIn('"opencode_cli_version"', cells)
        self.assertIn("historical_anchor", cells)
        self.assertIn("commentability", cells)
        self.assertIn("social_fit", cells)
        self.assertIn("social_fit_reason", cells)
        self.assertIn("срочная помощь", cells) 
        self.assertIn("maybe", cells)

    def test_vk_reader_has_conservative_pacing_and_stops_on_rate_limit(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn("request_delay_range=(2.0, 4.5)", "\n".join(
            "".join(cell.get("source", [])) for cell in json.loads(
                (ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8")
            )["cells"]
        ))
        self.assertIn("RATE_LIMIT_ERRORS = {6, 9, 429}", module)
        self.assertIn("self.rate_limited = True", module)

    def test_notebook_exports_a_full_calibration_audit_outside_sqlite(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        output = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        module = embedded_source("VK_MONITOR_SOURCE")
        prompt = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("audit_post=record_post_audit", cycle)
        self.assertIn("audit_source_sample=record_source_audit", cycle)
        self.assertIn("triage-audit.json", output)
        self.assertIn('"deterministic_prefilter"', cycle)
        self.assertIn("source_samples", output)
        self.assertIn("audit_post", module)
        self.assertIn("audit_source_sample", module)
        self.assertIn("первых переселенцев Калининградской области", prompt)
        self.assertIn("triage_audit_file", output)

    def test_embedded_modules_are_executed_and_export_runtime_api(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        source = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-embedded-sources"))
        namespace = {"__name__": "__main__"}
        exec(compile(source, "rkb-embedded-sources", "exec"), namespace)
        for name in ("Portfolio", "VKReader", "run_preview_cycle", "collect_wall"):
            self.assertIn(name, namespace)
        self.assertIn("vk_monitor", __import__("sys").modules)
        self.assertIn("comment_quality", __import__("sys").modules)

    def test_notebook_optional_vision_is_gated_and_non_fatal(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn("opencode/mimo-v2.6-flash-free", runtime)
        self.assertIn("opencode/nemotron-3.5-super-vl-free", runtime)
        self.assertIn('command.extend(["--file", str(Path(file_path).resolve())])', runtime)
        self.assertIn("run_opencode_visual_triage(", cycle)
        self.assertIn("should_request_visual_review(post, result)", cycle)
        self.assertIn('config.get("visual_review_posts_per_run", 2)', cycle)
        self.assertIn("def should_request_visual_review(", module)
        self.assertIn('len(re.sub(r"\\s+", " ", text).strip()) < 80', module)
        self.assertIn('attachment.get("type") != "photo"', module)
        self.assertIn('if not visible_text:', module)
        self.assertIn('"media_only_without_textual_anchor"', module)
        self.assertIn("TriageUnavailable", runtime)
        self.assertIn("VisionUnavailable", runtime)
        self.assertIn("visual_reviews_unavailable", cycle)

    def test_visual_model_output_needs_high_confidence_specific_anchor(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        runtime = "".join(next(cell["source"] for cell in json.loads(
            (ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8")
        )["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("def accept_visual_triage_refinement(", module)
        self.assertIn("accept_visual_triage_refinement(initial_triage, refined)", runtime)
        self.assertIn('refined.get("visual_anchor_confidence") != "high"', module)
        self.assertIn('not anchor.strip()', module)
        self.assertIn('refined.get("media_unverified") is not False', module)
        self.assertIn('refined.get("decision") == "keep" and not high_confidence_comment_candidate(refined)', module)

    def test_notebook_audit_contains_repost_origin_and_full_effective_text(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn('"effective_text_with_reposts": _candidate_text_with_reposts(post)', cycle)
        self.assertIn('"copy_history": _copy_history_context(post)', cycle)
        self.assertIn('"copy_history": _copy_history_context(post)', runtime)
        self.assertIn("reposted_textual_context", module)
        self.assertIn("profile_sample_last_relation", module)

    def test_notebook_exports_partial_results_after_opencode_provider_quota(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        module = embedded_source("VK_MONITOR_SOURCE")
        output = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        self.assertIn("provider.free-limit", runtime)
        self.assertIn("retryAfterMs", runtime)
        self.assertIn("TriageUnavailable", module)
        self.assertIn('status = "partial" if stop_reason or metrics["errors"] else "complete"', module)
        self.assertIn("preview-outbox.json", output)
        self.assertIn("run-receipt.json", output)

    def test_notebook_crawler_has_fixed_batch_limits_and_uses_small_public_lists(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn('config.get("wall_sources_per_run", 28)', cycle)
        self.assertIn('config.get("discovered_sources_per_run", 10)', cycle)
        self.assertIn('config.get("posts_per_source_per_run", 1)', cycle)
        self.assertIn('"members"', module)
        self.assertIn('"followers"', module)
        self.assertIn('"friends"', module)
        self.assertIn('"subscriptions"', module)
        self.assertIn('relations = ["members"]', module)
        self.assertIn("count=25", module)

    def test_notebook_does_not_fetch_private_github_sources_at_runtime(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertNotIn("raw.githubusercontent.com", cells)
        self.assertNotIn("urllib.request.urlopen", cells)



class RKBScreeningNotebookWiringTests(unittest.TestCase):
    def test_notebook_embeds_exact_rkb_screening_module(self):
        expected = (ROOT / "prototype/rkb_screening.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("RKB_SCREENING_SOURCE"), expected)

    def test_sync_monitor_binds_async_rkb_reader_to_one_persistent_loop(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("from rkb_screening import (", runtime)
        self.assertIn("AsyncSearchBridge()", runtime)
        self.assertIn("bridge.run(initialize(), timeout_seconds=120.0)", runtime)
        self.assertIn("bridge.run(async_search(query)", runtime)
        self.assertIn("bridge.run(close_runtime(), timeout_seconds=10.0)", runtime)
        self.assertIn("RKB_LOCAL_SEARCH = None", runtime)

    def test_first_triage_plans_queries_without_claiming_search_results(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn('"rkb_queries"', runtime)
        self.assertIn("run_opencode_rkb_screening", runtime)
        self.assertIn("local_rkb_reader_not_bound", runtime)
        self.assertIn("validate_assessment", runtime)
        self.assertIn('if triage.get("social_fit") == "intrusive"', runtime)
        self.assertIn('refined["social_fit"] = initial_triage["social_fit"]', runtime)

    def test_rkb_screen_runs_after_optional_visual_refinement(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        self.assertIn('result["rkb_screening"] = run_opencode_rkb_screening(post, result)', cycle)
        self.assertIn('refined["rkb_queries"] = list(result.get("rkb_queries") or [])', cycle)


if __name__ == "__main__":
    unittest.main()
)
        expected = (ROOT / "prototype/comment_quality.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("COMMENT_QUALITY_SOURCE"), expected)

    def test_notebook_embeds_exact_vk_monitor_source(self):
        expected = (ROOT / "prototype/vk_monitor.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("VK_MONITOR_SOURCE"), expected)

    def test_kernel_metadata_template_uses_matching_id_slug_and_title(self):
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], metadata["slug"])
        self.assertEqual(metadata["slug"], metadata["title"])
        self.assertEqual(metadata["slug"], "rkb-vk-comments-monitor")

    def test_notebook_uses_only_the_dedicated_rkb_comments_session(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('secret_payload.get("VK_USER_TOKEN_RKB_COMMENTS")', cells)
        self.assertNotIn("VK_SERVICE_TOKEN", cells)
        self.assertNotIn('secret_payload.get("VK_USER_TOKEN")', cells)

    def test_notebook_seeds_multiple_sources_from_guide_registry_without_fixed_channel(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertIn('config.get("sources", [])', cells)
        self.assertIn("source_origin=\"guide_registry\"", cells)
        self.assertIn('source_kind=str(source_spec.get("source_kind")', cells)
        self.assertIn("wall_sources_per_run", cells)
        self.assertIn("users.getSubscriptions", embedded_source("VK_MONITOR_SOURCE"))
        self.assertIn("friends.get", embedded_source("VK_MONITOR_SOURCE"))
        self.assertNotIn("eto_koenig", cells)
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], "rkb-vk-comments-monitor")

    def test_opencode_v2_is_installed_clean_and_runs_inside_kaggle(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn("https://opencode.ai/v2/install", cells)
        self.assertIn('OPENCODE_HOME = Path("/kaggle/working/opencode-clean-home")', cells)
        self.assertIn('"HOME": str(OPENCODE_HOME)', cells)
        self.assertIn('["bash", "-c", "curl -fsSL https://opencode.ai/v2/install | bash"]', cells)
        self.assertNotIn('secret_payload.get("OPENCODE_API_KEY")', cells)
        self.assertNotIn('os.environ["OPENCODE_API_KEY"]', cells)
        self.assertNotIn("UserSecretsClient", cells)
        self.assertIn('OPENCODE_BIN, "--version"', cells)
        self.assertIn('OPENCODE_VERSION.removeprefix("opencode v")', cells)
        self.assertIn('"opencode_runtime": "kaggle"', cells)
        self.assertIn('OPENCODE_BIN, "run", "--standalone"', cells)
        self.assertNotIn("DEV COVEER", cells.upper())

    def test_wall_text_is_persisted_only_after_both_filters(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        start = module.index("def collect_wall(")
        end = module.index("\ndef run_preview_cycle(", start)
        source = module[start:end]
        self.assertLess(source.index("deterministic_post_prefilter("), source.index("triage_post("))
        self.assertLess(source.index("triage_post("), source.index("store.save_wall_page("))
        self.assertIn("high_confidence_comment_candidate(triage)", source)
        self.assertIn('store.mark_scanned(owner, post_id, published_at, "maybe")', source)
        self.assertNotIn("store.save_wall_page(owner, items)", source)
        self.assertIn("scan_marks", module)

    def test_opencode_v2_notebook_records_only_shortlist_outputs(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('"shortlisted_posts_saved"', module)
        self.assertIn('"opencode_assessed"', module)
        self.assertIn('"opencode_cli_version"', cells)
        self.assertIn("historical_anchor", cells)
        self.assertIn("commentability", cells)
        self.assertIn("social_fit", cells)
        self.assertIn("social_fit_reason", cells)
        self.assertIn("срочная помощь", cells) 
        self.assertIn("maybe", cells)

    def test_vk_reader_has_conservative_pacing_and_stops_on_rate_limit(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn("request_delay_range=(2.0, 4.5)", "\n".join(
            "".join(cell.get("source", [])) for cell in json.loads(
                (ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8")
            )["cells"]
        ))
        self.assertIn("RATE_LIMIT_ERRORS = {6, 9, 429}", module)
        self.assertIn("self.rate_limited = True", module)

    def test_notebook_exports_a_full_calibration_audit_outside_sqlite(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        output = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        module = embedded_source("VK_MONITOR_SOURCE")
        prompt = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("audit_post=record_post_audit", cycle)
        self.assertIn("audit_source_sample=record_source_audit", cycle)
        self.assertIn("triage-audit.json", output)
        self.assertIn('"deterministic_prefilter"', cycle)
        self.assertIn("source_samples", output)
        self.assertIn("audit_post", module)
        self.assertIn("audit_source_sample", module)
        self.assertIn("первых переселенцев Калининградской области", prompt)
        self.assertIn("triage_audit_file", output)

    def test_embedded_modules_are_executed_and_export_runtime_api(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        source = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-embedded-sources"))
        namespace = {"__name__": "__main__"}
        exec(compile(source, "rkb-embedded-sources", "exec"), namespace)
        for name in ("Portfolio", "VKReader", "run_preview_cycle", "collect_wall"):
            self.assertIn(name, namespace)
        self.assertIn("vk_monitor", __import__("sys").modules)
        self.assertIn("comment_quality", __import__("sys").modules)

    def test_notebook_optional_vision_is_gated_and_non_fatal(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn("opencode/mimo-v2.6-flash-free", runtime)
        self.assertIn("opencode/nemotron-3.5-super-vl-free", runtime)
        self.assertIn('command.extend(["--file", str(Path(file_path).resolve())])', runtime)
        self.assertIn("run_opencode_visual_triage(", cycle)
        self.assertIn("should_request_visual_review(post, result)", cycle)
        self.assertIn('config.get("visual_review_posts_per_run", 2)', cycle)
        self.assertIn("def should_request_visual_review(", module)
        self.assertIn('len(re.sub(r"\\s+", " ", text).strip()) < 80', module)
        self.assertIn('attachment.get("type") != "photo"', module)
        self.assertIn('if not visible_text:', module)
        self.assertIn('"media_only_without_textual_anchor"', module)
        self.assertIn("TriageUnavailable", runtime)
        self.assertIn("VisionUnavailable", runtime)
        self.assertIn("visual_reviews_unavailable", cycle)

    def test_visual_model_output_needs_high_confidence_specific_anchor(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        runtime = "".join(next(cell["source"] for cell in json.loads(
            (ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8")
        )["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("def accept_visual_triage_refinement(", module)
        self.assertIn("accept_visual_triage_refinement(initial_triage, refined)", runtime)
        self.assertIn('refined.get("visual_anchor_confidence") != "high"', module)
        self.assertIn('not anchor.strip()', module)
        self.assertIn('refined.get("media_unverified") is not False', module)
        self.assertIn('refined.get("decision") == "keep" and not high_confidence_comment_candidate(refined)', module)

    def test_notebook_audit_contains_repost_origin_and_full_effective_text(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn('"effective_text_with_reposts": _candidate_text_with_reposts(post)', cycle)
        self.assertIn('"copy_history": _copy_history_context(post)', cycle)
        self.assertIn('"copy_history": _copy_history_context(post)', runtime)
        self.assertIn("reposted_textual_context", module)
        self.assertIn("profile_sample_last_relation", module)

    def test_notebook_exports_partial_results_after_opencode_provider_quota(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        module = embedded_source("VK_MONITOR_SOURCE")
        output = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        self.assertIn("provider.free-limit", runtime)
        self.assertIn("retryAfterMs", runtime)
        self.assertIn("TriageUnavailable", module)
        self.assertIn('status = "partial" if stop_reason or metrics["errors"] else "complete"', module)
        self.assertIn("preview-outbox.json", output)
        self.assertIn("run-receipt.json", output)

    def test_notebook_crawler_has_fixed_batch_limits_and_uses_small_public_lists(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn('config.get("wall_sources_per_run", 28)', cycle)
        self.assertIn('config.get("discovered_sources_per_run", 10)', cycle)
        self.assertIn('config.get("posts_per_source_per_run", 1)', cycle)
        self.assertIn('"members"', module)
        self.assertIn('"followers"', module)
        self.assertIn('"friends"', module)
        self.assertIn('"subscriptions"', module)
        self.assertIn('relations = ["members"]', module)
        self.assertIn("count=25", module)

    def test_notebook_does_not_fetch_private_github_sources_at_runtime(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertNotIn("raw.githubusercontent.com", cells)
        self.assertNotIn("urllib.request.urlopen", cells)



class RKBScreeningNotebookWiringTests(unittest.TestCase):
    def test_notebook_embeds_exact_rkb_screening_module(self):
        expected = (ROOT / "prototype/rkb_screening.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("RKB_SCREENING_SOURCE"), expected)

    def test_sync_monitor_binds_async_rkb_reader_to_one_persistent_loop(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("from rkb_screening import (", runtime)
        self.assertIn("AsyncSearchBridge()", runtime)
        self.assertIn("bridge.run(initialize(), timeout_seconds=120.0)", runtime)
        self.assertIn("bridge.run(async_search(query)", runtime)
        self.assertIn("bridge.run(close_runtime(), timeout_seconds=10.0)", runtime)
        self.assertIn("RKB_LOCAL_SEARCH = None", runtime)

    def test_first_triage_plans_queries_without_claiming_search_results(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn('"rkb_queries"', runtime)
        self.assertIn("run_opencode_rkb_screening", runtime)
        self.assertIn("local_rkb_reader_not_bound", runtime)
        self.assertIn("validate_assessment", runtime)
        self.assertIn('if triage.get("social_fit") == "intrusive"', runtime)
        self.assertIn('refined["social_fit"] = initial_triage["social_fit"]', runtime)

    def test_rkb_screen_runs_after_optional_visual_refinement(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        self.assertIn('result["rkb_screening"] = run_opencode_rkb_screening(post, result)', cycle)
        self.assertIn('refined["rkb_queries"] = list(result.get("rkb_queries") or [])', cycle)


if __name__ == "__main__":
    unittest.main()
,)
        self.assertNotIn("000b985b1cd88992c7b9e3d59a04d4dcade944d5", embedded)
        self.assertIn('"summarize_opencode_model_usage"', embedded)
        self.assertIn('"opencode_model_usage": model_usage', cycle)
        self.assertIn('"opencode_model_usage_summary": summarize_opencode_model_usage(model_usage)', cycle)

    def test_notebook_embeds_exact_editor_guard_source(self):
        expected = (ROOT / "prototype/comment_quality.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("COMMENT_QUALITY_SOURCE"), expected)

    def test_notebook_embeds_exact_vk_monitor_source(self):
        expected = (ROOT / "prototype/vk_monitor.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("VK_MONITOR_SOURCE"), expected)

    def test_kernel_metadata_template_uses_matching_id_slug_and_title(self):
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], metadata["slug"])
        self.assertEqual(metadata["slug"], metadata["title"])
        self.assertEqual(metadata["slug"], "rkb-vk-comments-monitor")

    def test_notebook_uses_only_the_dedicated_rkb_comments_session(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('secret_payload.get("VK_USER_TOKEN_RKB_COMMENTS")', cells)
        self.assertNotIn("VK_SERVICE_TOKEN", cells)
        self.assertNotIn('secret_payload.get("VK_USER_TOKEN")', cells)

    def test_notebook_seeds_multiple_sources_from_guide_registry_without_fixed_channel(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        metadata = json.loads((ROOT / "kernel-metadata.template.json").read_text(encoding="utf-8"))
        self.assertIn('config.get("sources", [])', cells)
        self.assertIn("source_origin=\"guide_registry\"", cells)
        self.assertIn('source_kind=str(source_spec.get("source_kind")', cells)
        self.assertIn("wall_sources_per_run", cells)
        self.assertIn("users.getSubscriptions", embedded_source("VK_MONITOR_SOURCE"))
        self.assertIn("friends.get", embedded_source("VK_MONITOR_SOURCE"))
        self.assertNotIn("eto_koenig", cells)
        self.assertEqual(metadata["id"].rsplit("/", 1)[-1], "rkb-vk-comments-monitor")

    def test_opencode_v2_is_installed_clean_and_runs_inside_kaggle(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn("https://opencode.ai/v2/install", cells)
        self.assertIn('OPENCODE_HOME = Path("/kaggle/working/opencode-clean-home")', cells)
        self.assertIn('"HOME": str(OPENCODE_HOME)', cells)
        self.assertIn('["bash", "-c", "curl -fsSL https://opencode.ai/v2/install | bash"]', cells)
        self.assertNotIn('secret_payload.get("OPENCODE_API_KEY")', cells)
        self.assertNotIn('os.environ["OPENCODE_API_KEY"]', cells)
        self.assertNotIn("UserSecretsClient", cells)
        self.assertIn('OPENCODE_BIN, "--version"', cells)
        self.assertIn('OPENCODE_VERSION.removeprefix("opencode v")', cells)
        self.assertIn('"opencode_runtime": "kaggle"', cells)
        self.assertIn('OPENCODE_BIN, "run", "--standalone"', cells)
        self.assertNotIn("DEV COVEER", cells.upper())

    def test_wall_text_is_persisted_only_after_both_filters(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        start = module.index("def collect_wall(")
        end = module.index("\ndef run_preview_cycle(", start)
        source = module[start:end]
        self.assertLess(source.index("deterministic_post_prefilter("), source.index("triage_post("))
        self.assertLess(source.index("triage_post("), source.index("store.save_wall_page("))
        self.assertIn("high_confidence_comment_candidate(triage)", source)
        self.assertIn('store.mark_scanned(owner, post_id, published_at, "maybe")', source)
        self.assertNotIn("store.save_wall_page(owner, items)", source)
        self.assertIn("scan_marks", module)

    def test_opencode_v2_notebook_records_only_shortlist_outputs(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertIn('"shortlisted_posts_saved"', module)
        self.assertIn('"opencode_assessed"', module)
        self.assertIn('"opencode_cli_version"', cells)
        self.assertIn("historical_anchor", cells)
        self.assertIn("commentability", cells)
        self.assertIn("social_fit", cells)
        self.assertIn("social_fit_reason", cells)
        self.assertIn("срочная помощь", cells) 
        self.assertIn("maybe", cells)

    def test_vk_reader_has_conservative_pacing_and_stops_on_rate_limit(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn("request_delay_range=(2.0, 4.5)", "\n".join(
            "".join(cell.get("source", [])) for cell in json.loads(
                (ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8")
            )["cells"]
        ))
        self.assertIn("RATE_LIMIT_ERRORS = {6, 9, 429}", module)
        self.assertIn("self.rate_limited = True", module)

    def test_notebook_exports_a_full_calibration_audit_outside_sqlite(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        output = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        module = embedded_source("VK_MONITOR_SOURCE")
        prompt = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("audit_post=record_post_audit", cycle)
        self.assertIn("audit_source_sample=record_source_audit", cycle)
        self.assertIn("triage-audit.json", output)
        self.assertIn('"deterministic_prefilter"', cycle)
        self.assertIn("source_samples", output)
        self.assertIn("audit_post", module)
        self.assertIn("audit_source_sample", module)
        self.assertIn("первых переселенцев Калининградской области", prompt)
        self.assertIn("triage_audit_file", output)

    def test_embedded_modules_are_executed_and_export_runtime_api(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        source = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-embedded-sources"))
        namespace = {"__name__": "__main__"}
        exec(compile(source, "rkb-embedded-sources", "exec"), namespace)
        for name in ("Portfolio", "VKReader", "run_preview_cycle", "collect_wall"):
            self.assertIn(name, namespace)
        self.assertIn("vk_monitor", __import__("sys").modules)
        self.assertIn("comment_quality", __import__("sys").modules)

    def test_notebook_optional_vision_is_gated_and_non_fatal(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn("opencode/mimo-v2.6-flash-free", runtime)
        self.assertIn("opencode/nemotron-3.5-super-vl-free", runtime)
        self.assertIn('command.extend(["--file", str(Path(file_path).resolve())])', runtime)
        self.assertIn("run_opencode_visual_triage(", cycle)
        self.assertIn("should_request_visual_review(post, result)", cycle)
        self.assertIn('config.get("visual_review_posts_per_run", 2)', cycle)
        self.assertIn("def should_request_visual_review(", module)
        self.assertIn('len(re.sub(r"\\s+", " ", text).strip()) < 80', module)
        self.assertIn('attachment.get("type") != "photo"', module)
        self.assertIn('if not visible_text:', module)
        self.assertIn('"media_only_without_textual_anchor"', module)
        self.assertIn("TriageUnavailable", runtime)
        self.assertIn("VisionUnavailable", runtime)
        self.assertIn("visual_reviews_unavailable", cycle)

    def test_visual_model_output_needs_high_confidence_specific_anchor(self):
        module = embedded_source("VK_MONITOR_SOURCE")
        runtime = "".join(next(cell["source"] for cell in json.loads(
            (ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8")
        )["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("def accept_visual_triage_refinement(", module)
        self.assertIn("accept_visual_triage_refinement(initial_triage, refined)", runtime)
        self.assertIn('refined.get("visual_anchor_confidence") != "high"', module)
        self.assertIn('not anchor.strip()', module)
        self.assertIn('refined.get("media_unverified") is not False', module)
        self.assertIn('refined.get("decision") == "keep" and not high_confidence_comment_candidate(refined)', module)

    def test_notebook_audit_contains_repost_origin_and_full_effective_text(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn('"effective_text_with_reposts": _candidate_text_with_reposts(post)', cycle)
        self.assertIn('"copy_history": _copy_history_context(post)', cycle)
        self.assertIn('"copy_history": _copy_history_context(post)', runtime)
        self.assertIn("reposted_textual_context", module)
        self.assertIn("profile_sample_last_relation", module)

    def test_notebook_exports_partial_results_after_opencode_provider_quota(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        module = embedded_source("VK_MONITOR_SOURCE")
        output = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        self.assertIn("provider.free-limit", runtime)
        self.assertIn("retryAfterMs", runtime)
        self.assertIn("TriageUnavailable", module)
        self.assertIn('status = "partial" if stop_reason or metrics["errors"] else "complete"', module)
        self.assertIn("preview-outbox.json", output)
        self.assertIn("run-receipt.json", output)

    def test_notebook_crawler_has_fixed_batch_limits_and_uses_small_public_lists(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        module = embedded_source("VK_MONITOR_SOURCE")
        self.assertIn('config.get("wall_sources_per_run", 28)', cycle)
        self.assertIn('config.get("discovered_sources_per_run", 10)', cycle)
        self.assertIn('config.get("posts_per_source_per_run", 1)', cycle)
        self.assertIn('"members"', module)
        self.assertIn('"followers"', module)
        self.assertIn('"friends"', module)
        self.assertIn('"subscriptions"', module)
        self.assertIn('relations = ["members"]', module)
        self.assertIn("count=25", module)

    def test_notebook_does_not_fetch_private_github_sources_at_runtime(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = "\n".join("".join(cell.get("source", [])) for cell in notebook.get("cells", []))
        self.assertNotIn("raw.githubusercontent.com", cells)
        self.assertNotIn("urllib.request.urlopen", cells)



class RKBScreeningNotebookWiringTests(unittest.TestCase):
    def test_notebook_embeds_exact_rkb_screening_module(self):
        expected = (ROOT / "prototype/rkb_screening.py").read_text(encoding="utf-8")
        self.assertEqual(embedded_source("RKB_SCREENING_SOURCE"), expected)

    def test_sync_monitor_binds_async_rkb_reader_to_one_persistent_loop(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("from rkb_screening import (", runtime)
        self.assertIn("AsyncSearchBridge()", runtime)
        self.assertIn("bridge.run(initialize(), timeout_seconds=120.0)", runtime)
        self.assertIn("bridge.run(async_search(query)", runtime)
        self.assertIn("bridge.run(close_runtime(), timeout_seconds=10.0)", runtime)
        self.assertIn("RKB_LOCAL_SEARCH = None", runtime)

    def test_first_triage_plans_queries_without_claiming_search_results(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn('"rkb_queries"', runtime)
        self.assertIn("run_opencode_rkb_screening", runtime)
        self.assertIn("local_rkb_reader_not_bound", runtime)
        self.assertIn("validate_assessment", runtime)
        self.assertIn('if triage.get("social_fit") == "intrusive"', runtime)
        self.assertIn('refined["social_fit"] = initial_triage["social_fit"]', runtime)

    def test_rkb_screen_runs_after_optional_visual_refinement(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        self.assertIn('result["rkb_screening"] = run_opencode_rkb_screening(post, result)', cycle)
        self.assertIn('refined["rkb_queries"] = list(result.get("rkb_queries") or [])', cycle)


if __name__ == "__main__":
    unittest.main()
