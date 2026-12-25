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

    def test_opencode_catalog_uses_all_zero_cost_text_models_without_a_pool_ceiling(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        tree = ast.parse(runtime)
        helper_names = {
            "_opencode_price_is_zero",
            "_opencode_all_explicit_prices_zero",
            "_opencode_catalog_models",
            "_opencode_text_model_pool",
        }
        helpers = [
            node for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name in helper_names
        ]
        self.assertEqual({node.name for node in helpers}, helper_names)
        namespace = {}
        exec(compile(ast.Module(body=helpers, type_ignores=[]), "opencode-catalog-helpers", "exec"), namespace)

        def model(model_id, *, input_price=0, output_price=0, input_modalities=None,
                  output_modalities=None, variants=None, cost=None):
            return {
                "id": model_id,
                "name": model_id,
                "owned_by": "opencode",
                "type": "chat",
                "cost": cost if cost is not None else {"text": {
                    "input": {"price": input_price},
                    "output": {"price": output_price},
                }},
                "modalities": {
                    "input": input_modalities if input_modalities is not None else ["text"],
                    "output": output_modalities if output_modalities is not None else ["text"],
                },
                "capabilities": {"tools": False},
                "variants": variants if variants is not None else [],
            }

        free_models = [model(f"catalog-free-{index}") for index in range(12)]
        excluded_models = [
            model("paid-output", output_price=0.01),
            model("unknown-output", output_price=None),
            model("non-text-output", output_modalities=["image"]),
            model("paid-variant", variants={"fast": {"cost": {"text": {"output": {"price": 0.02}}}}}),
            model("paid-cache", cost={"text": {
                "input": {"price": 0, "cache": {"read": 0.001}},
                "output": {"price": 0},
            }}),
            model("unknown-cache", cost={"text": {
                "input": {"price": 0, "cache": {"write": None}},
                "output": {"price": 0},
            }}),
        ]
        paid_image_only = model("paid-image", cost={
            "text": {"input": {"price": 0}, "output": {"price": 0}},
            "image": {"input": {"price": 0.2}},
        })
        catalog = namespace["_opencode_catalog_models"]({"data": free_models + excluded_models + [paid_image_only]})
        self.assertEqual(len(catalog), 19)
        candidates = [item for item in catalog if item["free_text_candidate"]]
        pool = namespace["_opencode_text_model_pool"](candidates)
        self.assertEqual(len(pool), 13)
        self.assertEqual(pool, [f"opencode/catalog-free-{index}" for index in range(12)] + ["opencode/paid-image"])
        by_id = {item["model_id"]: item for item in catalog}
        for model_id in ("paid-output", "unknown-output", "non-text-output", "paid-variant", "paid-cache", "unknown-cache"):
            self.assertFalse(by_id[f"opencode/{model_id}"]["free_text_candidate"])
        self.assertTrue(by_id["opencode/paid-image"]["free_text_candidate"])
        self.assertEqual(by_id["opencode/catalog-free-0"]["cost"], free_models[0]["cost"])
        self.assertEqual(by_id["opencode/catalog-free-0"]["capabilities"], {"tools": False})
        self.assertIn(
            'OPENCODE_TEXT_MODEL_POOL = _opencode_text_model_pool(OPENCODE_FREE_TEXT_MODELS)',
            runtime,
        )
        self.assertIn('if inventory["status"] == "ok":', runtime)

    def test_unavailable_opencode_catalog_keeps_the_existing_runtime_tested_fallback(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("OPENCODE_TEXT_MODEL_POOL = list(dict.fromkeys(", runtime)
        self.assertIn("OPENCODE_FREE_TEXT_MODELS = list(VERIFIED_FREE_TEXT_MODELS)", runtime)
        refresh = next(
            node for node in ast.parse(runtime).body
            if isinstance(node, ast.FunctionDef) and node.name == "_refresh_opencode_free_model_inventory"
        )
        refresh_source = ast.get_source_segment(runtime, refresh)
        self.assertIn('if inventory["status"] == "ok":', refresh_source)
        self.assertNotIn("verified_ids", refresh_source)
        self.assertNotIn("OPENCODE_FREE_TEXT_MODELS = list(VERIFIED_FREE_TEXT_MODELS)", refresh_source)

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
            "crawler_communities_review_pending_before", "crawler_profiles_review_pending_before",
            "crawler_communities_review_pending_after", "crawler_profiles_review_pending_after",
            "new_posts_seen", "posts_rechecked",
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
        self.assertIn('config.get("discovered_sources_per_run", 20)', cycle)

    def test_notebook_groups_physical_opencode_usage_by_model_variant_task_and_status(self):
        from prototype.vk_monitor import summarize_opencode_model_usage

        rows = [
            {"model_id": "opencode/deepseek-v4.1-flash-free", "variant": None, "task_type": "post", "context": "post 10", "status": "inference_ok"},
            {"model_id": "opencode/deepseek-v4.1-flash-free", "variant": None, "task_type": "post", "context": "post 11", "status": "inference_ok"},
            {"model_id": "opencode/deepseek-v4.1-flash-free", "variant": "fast", "task_type": "post", "context": "post 12", "status": "inference_ok"},
            {"model_id": "opencode/deepseek-v4.1-flash-free", "variant": None, "task_type": "post", "context": "post 13", "status": "provider_free_limit", "retry_after_ms": 2100},
            {"model_id": "opencode/big-pickle", "variant": None, "task_type": "source", "context": "new source -4", "status": "inference_error"},
            {"model_id": "opencode/mimo-v2.6-flash-free", "variant": None, "task_type": "vision", "context": "visual post 9", "status": "timeout"},
            {"model_id": "opencode/big-pickle", "variant": None, "task_type": "rkb_evidence", "context": "RKB evidence review post 1", "status": "invalid_json"},
            {"model_id": "opencode/unknown", "context": "post 99", "status": "invalid_json"},
        ]
        summary = summarize_opencode_model_usage(rows)
        grouped = {
            (row["model_id"], row["variant"], row["task_type"], row["status"]): row["attempts"]
            for row in summary["groups"]
        }
        self.assertEqual(summary["total_attempts"], len(rows))
        self.assertEqual(sum(grouped.values()), len(rows))
        self.assertEqual(rows[3]["retry_after_ms"], 2100)
        self.assertEqual(grouped, {
            ("opencode/big-pickle", None, "rkb_evidence", "invalid_json"): 1,
            ("opencode/big-pickle", None, "source", "inference_error"): 1,
            ("opencode/deepseek-v4.1-flash-free", None, "post", "inference_ok"): 2,
            ("opencode/deepseek-v4.1-flash-free", "fast", "post", "inference_ok"): 1,
            ("opencode/deepseek-v4.1-flash-free", None, "post", "provider_free_limit"): 1,
            ("opencode/mimo-v2.6-flash-free", None, "vision", "timeout"): 1,
            ("opencode/unknown", None, "unknown", "invalid_json"): 1,
        })
        embedded = "".join(next(cell["source"] for cell in json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))["cells"] if cell.get("id") == "rkb-embedded-sources"))
        self.assertEqual(re.findall(r'(?m)^SOURCE_COMMIT = "([0-9a-f]{40})"$', embedded), ["3aae0a0afa5bdf6b84bf93676e442d354ddd6069"])

    def test_notebook_records_explicit_opencode_dimensions_for_every_cli_attempt(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = {cell.get("id"): "".join(cell.get("source", [])) for cell in notebook["cells"]}
        runtime, cycle = cells["rkb-opencode-runtime"], cells["rkb-filter-and-opencode"]
        tree = ast.parse(runtime)
        run = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "_run_opencode_json")
        appends = [
            node for node in ast.walk(run)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
            and node.func.attr == "append" and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "OPENCODE_MODEL_USAGE"
        ]
        self.assertEqual(len(appends), 6)
        fields_by_call = [
            {key.value: value for key, value in zip(call.args[0].keys, call.args[0].values) if isinstance(key, ast.Constant)}
            for call in appends
        ]
        for fields in fields_by_call:
            self.assertTrue({"model_id", "task_type", "variant", "context", "status"} <= set(fields))
            self.assertIsNone(fields["variant"].value)
            self.assertEqual(fields["task_type"].id, "task_type")
        quota_rows = [fields for fields in fields_by_call if "retry_after_ms" in fields]
        self.assertEqual(len(quota_rows), 2)
        self.assertTrue(all(isinstance(row["retry_after_ms"], ast.Name) and row["retry_after_ms"].id == "retry_after_ms" for row in quota_rows))
        dispatches = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "_run_opencode_json"
        ]
        task_types = [
            next((keyword.value.value for keyword in call.keywords if keyword.arg == "task_type"), None)
            for call in dispatches
        ]
        self.assertCountEqual(task_types, ["post", "source", "vision", "rkb_evidence"])
        for task in ("post", "source", "vision", "rkb_evidence"):
            self.assertIn(f'row.get("task_type") == "{task}"', cycle)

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
        self.assertIn('store.mark_scanned(owner, post_id, published_at, "maybe_reviewed")', source)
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
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        self.assertIn("max_requests=80", cycle)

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
        self.assertIn('config.get("discovered_sources_per_run", 20)', cycle)
        self.assertIn('profile_samples=min(max(int(config.get("discovered_sources_per_run", 20)), 0), 20)', cycle)
        self.assertIn('crawler_decision_budget = min(max(int(config.get("discovered_sources_per_run", 20)), 0), 20)', cycle)
        self.assertIn('config.get("posts_per_source_per_run", 1)', cycle)
        self.assertIn('"members"', module)
        self.assertIn('"followers"', module)
        self.assertIn('"friends"', module)
        self.assertIn('"subscriptions"', module)
        self.assertIn('relations = ["members"]', module)
        self.assertIn("count=25", module)

    def test_opencode_runtime_disables_external_web_search_and_fetch(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        tree = ast.parse(runtime)
        config_assignment = next(
            node for node in tree.body
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "OPENCODE_TOOL_CONFIG" for target in node.targets)
        )
        config = ast.literal_eval(config_assignment.value)
        self.assertIs(config["websearch"], False)
        self.assertEqual(config["permissions"], [
            {"action": "webfetch", "resource": "*", "effect": "deny"},
        ])
        self.assertEqual(config["policies"], [
            {"action": "websearch.use", "resource": "*", "effect": "deny"},
            {"action": "tool.use", "resource": "websearch:*", "effect": "deny"},
            {"action": "tool.use", "resource": "webfetch:*", "effect": "deny"},
        ])
        self.assertIn('OPENCODE_CONFIG_DIR = Path(OPENCODE_ENV["OPENCODE_CONFIG_DIR"])', runtime)
        self.assertIn('"OPENCODE_CONFIG_DIR": str(OPENCODE_HOME / ".config" / "opencode")', runtime)
        self.assertIn('if key.startswith("OPENCODE_"):', runtime)
        write_config = '(OPENCODE_CONFIG_DIR / "opencode.json").write_text('
        self.assertIn(write_config, runtime)
        self.assertLess(runtime.index(write_config), runtime.index("install_result = subprocess.run("))
        run_start = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "_run_opencode_json")
        run_call = next(
            node for node in ast.walk(run_start)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "subprocess"
            and node.func.attr == "run"
            and any(keyword.arg == "env" for keyword in node.keywords)
        )
        env_arg = next(keyword.value for keyword in run_call.keywords if keyword.arg == "env")
        self.assertEqual(ast.unparse(env_arg), "dict(OPENCODE_ENV or {})")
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

    def test_commercial_workshops_and_public_events_are_not_intrusive_by_default(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("Не ставь social_fit=intrusive только потому", runtime)
        self.assertIn("анонсирует мастер-класс, экскурсию или публичное мероприятие", runtime)
        self.assertIn("исторической релевантности и commentability", runtime)

    def test_rkb_screen_runs_after_optional_visual_refinement(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        self.assertIn('result["rkb_screening"] = run_opencode_rkb_screening(post, result)', cycle)
        self.assertIn('refined["rkb_queries"] = list(result.get("rkb_queries") or [])', cycle)



class OpenCodeInvalidPostOutputTests(unittest.TestCase):
    def test_invalid_regional_relevance_is_recorded_as_a_partial_triage_error(self):
        from typing import Any, Mapping

        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(
            cell["source"] for cell in notebook["cells"]
            if cell.get("id") == "rkb-opencode-runtime"
        ))
        module = embedded_source("VK_MONITOR_SOURCE")

        module_tree = ast.parse(module)
        validator = next(
            node for node in module_tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "validate_opencode_triage"
        )
        unavailable = next(
            node for node in module_tree.body
            if isinstance(node, ast.ClassDef) and node.name == "TriageUnavailable"
        )
        namespace = {"Any": Any, "Mapping": Mapping}
        exec(compile(
            ast.Module(body=[unavailable, validator], type_ignores=[]),
            "vk-triage-validation", "exec",
        ), namespace)

        calls = {"inference": 0}
        invalid_model_result = {
            "post_id": 7301,
            "decision": "keep",
            "history_relevance": "strong",
            "regional_relevance": "not-a-supported-region",
        }

        def fake_inference(prompt, *, context, task_type):
            calls["inference"] += 1
            self.assertEqual(context, "post 7301")
            self.assertEqual(task_type, "post")
            return invalid_model_result

        runtime_tree = ast.parse(runtime)
        post_triage = next(
            node for node in runtime_tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "run_opencode_post_triage"
        )
        namespace.update({
            "json": json,
            "_attachment_references": lambda attachments: [],
            "_copy_history_context": lambda post: [],
            "_run_opencode_json": fake_inference,
            "OPENCODE_LAST_USED_MODEL": "opencode/test-free",
            "OPENCODE_MODEL": "opencode/primary-free",
        })
        exec(compile(
            ast.Module(body=[post_triage], type_ignores=[]),
            "opencode-post-triage", "exec",
        ), namespace)

        with self.assertRaises(namespace["TriageUnavailable"]) as raised:
            namespace["run_opencode_post_triage"](
                {"id": 7301, "date": 1, "text": "A historical local post", "attachments": []},
                source_title="test source",
                source_type="community",
                source_region_context="Kaliningrad Oblast",
            )

        self.assertEqual(raised.exception.reason, "opencode_invalid_output")
        self.assertEqual(
            raised.exception.context,
            "post 7301; model=opencode/test-free; OpenCode regional_relevance is invalid",
        )
        self.assertEqual(calls["inference"], 1)



    def test_monitor_cell_is_line_split_and_defines_run_result_before_claim_cell(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = next(cell for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode")
        source_lines = cycle.get("source", [])
        self.assertGreater(len(source_lines), 250)
        self.assertTrue(all(line.endswith("\n") for line in source_lines[:-1]))
        source = "".join(source_lines)
        tree = ast.parse(source)
        assignments = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "run_result" for target in node.targets)
        ]
        self.assertGreaterEqual(len(assignments), 2)
        self.assertIn("run_preview_cycle(", source)
        self.assertIn("run_result = {", source)
        preview = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        self.assertIn('run_result["run_id"]', preview)
        self.assertIn("max_requests=80", source)

    def test_opencode_text_timeout_advances_to_next_model_without_retrying_same_context(self):
        import subprocess
        from types import SimpleNamespace
        from unittest.mock import Mock

        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        tree = ast.parse(runtime)
        wanted = {
            "_opencode_text_model_candidates",
            "_advance_opencode_text_model",
            "_run_opencode_json",
        }
        helpers = [
            node for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name in wanted
        ]
        self.assertEqual({node.name for node in helpers}, wanted)

        calls = Mock(side_effect=[
            subprocess.TimeoutExpired(cmd=["opencode"], timeout=180),
            SimpleNamespace(returncode=0, stdout="{}", stderr=""),
        ])
        fake_subprocess = SimpleNamespace(TimeoutExpired=subprocess.TimeoutExpired, run=calls)

        class FakeTriageUnavailable(RuntimeError):
            def __init__(self, reason, *, context=None, retry_after_ms=None):
                super().__init__(reason)
                self.reason = reason
                self.context = context
                self.retry_after_ms = retry_after_ms

        namespace = {
            "Path": Path,
            "subprocess": fake_subprocess,
            "OPENCODE_BIN": "opencode",
            "OPENCODE_MODEL": "primary",
            "OPENCODE_WORKDIR": ROOT,
            "OPENCODE_ENV": {},
            "OPENCODE_TIMEOUT_SECONDS": 180,
            "OPENCODE_TEXT_MODEL_POOL": ["primary", "fallback"],
            "OPENCODE_MODEL_ROTATION_INDEX": 0,
            "OPENCODE_EXHAUSTED_MODELS": set(),
            "OPENCODE_MODEL_LIMITS": {},
            "OPENCODE_MODEL_USAGE": [],
            "OPENCODE_LAST_USED_MODEL": None,
            "TriageUnavailable": FakeTriageUnavailable,
            "VisionUnavailable": RuntimeError,
            "_opencode_provider_limit": lambda raw: (None, None),
            "parse_opencode_json_events": lambda raw: {"decision": "review"},
        }
        exec(compile(ast.Module(body=helpers, type_ignores=[]), "opencode-timeout-fallback", "exec"), namespace)

        result = namespace["_run_opencode_json"]("source prompt", context="new source 1", task_type="source")

        self.assertEqual(result, {"decision": "review"})
        self.assertEqual(calls.call_count, 2)
        self.assertEqual(calls.call_args_list[0].args[0][calls.call_args_list[0].args[0].index("--model") + 1], "primary")
        self.assertEqual(calls.call_args_list[1].args[0][calls.call_args_list[1].args[0].index("--model") + 1], "fallback")
        self.assertEqual(
            [(row["model_id"], row["status"]) for row in namespace["OPENCODE_MODEL_USAGE"]],
            [("primary", "timeout"), ("fallback", "inference_ok")],
        )
        self.assertEqual(namespace["OPENCODE_LAST_USED_MODEL"], "fallback")
        self.assertEqual(namespace["OPENCODE_MODEL_ROTATION_INDEX"], 0)

    def test_opencode_runner_round_robins_all_eight_configured_text_models(self):
        import subprocess
        from types import SimpleNamespace
        from unittest.mock import Mock

        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        tree = ast.parse(runtime)

        primary_assignment = next(
            node for node in ast.walk(tree)
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "OPENCODE_MODEL" for target in node.targets)
            and 'config.get("opencode_primary_text_model")' in ast.get_source_segment(runtime, node)
        )
        alternatives_assignment = next(
            node for node in ast.walk(tree)
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "VERIFIED_FREE_TEXT_MODELS" for target in node.targets)
        )
        pool_assignment = next(
            node for node in ast.walk(tree)
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "OPENCODE_TEXT_MODEL_POOL" for target in node.targets)
        )
        wanted = {
            "_opencode_text_model_candidates",
            "_advance_opencode_text_model",
            "_run_opencode_json",
        }
        helpers = [
            node for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name in wanted
        ]
        self.assertEqual({node.name for node in helpers}, wanted)

        calls = Mock(side_effect=[
            SimpleNamespace(returncode=0, stdout='{"decision":"keep"}', stderr="")
            for _ in range(8)
        ])
        fake_subprocess = SimpleNamespace(TimeoutExpired=subprocess.TimeoutExpired, run=calls)
        namespace = {
            "config": {"opencode_primary_text_model": "opencode/big-pickle"},
            "Path": Path,
            "subprocess": fake_subprocess,
            "OPENCODE_BIN": "opencode",
            "OPENCODE_WORKDIR": ROOT,
            "OPENCODE_ENV": {},
            "OPENCODE_TIMEOUT_SECONDS": 180,
            "OPENCODE_MODEL_USAGE": [],
            "OPENCODE_EXHAUSTED_MODELS": set(),
            "OPENCODE_MODEL_LIMITS": {},
            "OPENCODE_LAST_USED_MODEL": None,
            "OPENCODE_MODEL_ROTATION_INDEX": 0,
            "TriageUnavailable": RuntimeError,
            "VisionUnavailable": RuntimeError,
            "_opencode_provider_limit": lambda raw: (None, None),
            "parse_opencode_json_events": lambda raw: {"decision": "keep"},
        }
        assignments_and_helpers = [
            primary_assignment, alternatives_assignment, pool_assignment, *helpers
        ]
        exec(
            compile(ast.Module(body=assignments_and_helpers, type_ignores=[]), "eight-model-round-robin", "exec"),
            namespace,
        )

        pool = namespace["OPENCODE_TEXT_MODEL_POOL"]
        self.assertEqual(len(pool), 8)
        results = [
            namespace["_run_opencode_json"]("source prompt", context=f"new source {index}", task_type="source")
            for index in range(8)
        ]
        called_models = [
            call.args[0][call.args[0].index("--model") + 1]
            for call in calls.call_args_list
        ]
        self.assertEqual(results, [{"decision": "keep"}] * 8)
        self.assertEqual(called_models, pool)
        self.assertEqual(
            [(row["model_id"], row["status"]) for row in namespace["OPENCODE_MODEL_USAGE"]],
            [(model_id, "inference_ok") for model_id in pool],
        )
        self.assertEqual(namespace["OPENCODE_MODEL_ROTATION_INDEX"], 0)
        self.assertEqual(namespace["OPENCODE_LAST_USED_MODEL"], pool[-1])
        self.assertEqual(namespace["OPENCODE_EXHAUSTED_MODELS"], set())


    def test_opencode_text_models_rotate_and_skip_a_model_after_its_own_free_limit(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        tree = ast.parse(runtime)
        helpers = [
            node for node in tree.body
            if isinstance(node, ast.FunctionDef)
            and node.name in {"_opencode_text_model_candidates", "_advance_opencode_text_model"}
        ]
        self.assertEqual({node.name for node in helpers}, {"_opencode_text_model_candidates", "_advance_opencode_text_model"})
        namespace = {
            "OPENCODE_TEXT_MODEL_POOL": ["m1", "m2", "m3"],
            "OPENCODE_MODEL_ROTATION_INDEX": 0,
            "OPENCODE_EXHAUSTED_MODELS": set(),
        }
        exec(compile(ast.Module(body=helpers, type_ignores=[]), "model-rotation", "exec"), namespace)
        candidates = namespace["_opencode_text_model_candidates"]
        advance = namespace["_advance_opencode_text_model"]
        self.assertEqual(candidates(), ["m1", "m2", "m3"])
        advance("m1")
        self.assertEqual(candidates(), ["m2", "m3", "m1"])
        namespace["OPENCODE_EXHAUSTED_MODELS"].add("m2")
        advance("m2")
        self.assertEqual(candidates(), ["m3", "m1"])
        self.assertIn("candidate_models = _opencode_text_model_candidates()", runtime)
        self.assertEqual(runtime.count("_advance_opencode_text_model(candidate_model)"), 4)
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        self.assertIn('"opencode_text_model_pool_ids": list(OPENCODE_TEXT_MODEL_POOL)', cycle)



    def test_opencode_provider_free_limit_exhausts_only_one_text_model_and_falls_back(self):
        import subprocess
        from types import SimpleNamespace
        from unittest.mock import Mock

        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        tree = ast.parse(runtime)
        wanted = {
            "_opencode_text_model_candidates",
            "_advance_opencode_text_model",
            "_run_opencode_json",
        }
        helpers = [
            node for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name in wanted
        ]
        self.assertEqual({node.name for node in helpers}, wanted)

        calls = Mock(side_effect=[
            SimpleNamespace(returncode=0, stdout='{"error":"provider.free-limit"}', stderr=""),
            SimpleNamespace(returncode=0, stdout='{"decision":"keep"}', stderr=""),
        ])
        fake_subprocess = SimpleNamespace(TimeoutExpired=subprocess.TimeoutExpired, run=calls)

        class FakeTriageUnavailable(RuntimeError):
            def __init__(self, reason, *, context=None, retry_after_ms=None):
                super().__init__(reason)
                self.reason = reason
                self.context = context
                self.retry_after_ms = retry_after_ms

        namespace = {
            "Path": Path,
            "subprocess": fake_subprocess,
            "OPENCODE_BIN": "opencode",
            "OPENCODE_MODEL": "primary",
            "OPENCODE_WORKDIR": ROOT,
            "OPENCODE_ENV": {},
            "OPENCODE_TIMEOUT_SECONDS": 180,
            "OPENCODE_TEXT_MODEL_POOL": ["primary", "fallback", "third"],
            "OPENCODE_MODEL_ROTATION_INDEX": 0,
            "OPENCODE_EXHAUSTED_MODELS": set(),
            "OPENCODE_MODEL_LIMITS": {},
            "OPENCODE_MODEL_USAGE": [],
            "OPENCODE_LAST_USED_MODEL": None,
            "TriageUnavailable": FakeTriageUnavailable,
            "VisionUnavailable": RuntimeError,
            "_opencode_provider_limit": lambda raw: (
                ("provider_free_limit", 123456) if "provider.free-limit" in raw else (None, None)
            ),
            "parse_opencode_json_events": lambda raw: {"decision": "keep"},
        }
        exec(compile(ast.Module(body=helpers, type_ignores=[]), "provider-free-limit-fallback", "exec"), namespace)

        result = namespace["_run_opencode_json"]("source prompt", context="new source 101", task_type="source")

        model_args = [
            call.args[0][call.args[0].index("--model") + 1]
            for call in calls.call_args_list
        ]
        self.assertEqual(result, {"decision": "keep"})
        self.assertEqual(model_args, ["primary", "fallback"])
        self.assertEqual(calls.call_count, 2)
        self.assertEqual(
            [(row["model_id"], row["status"]) for row in namespace["OPENCODE_MODEL_USAGE"]],
            [("primary", "provider_free_limit"), ("fallback", "inference_ok")],
        )
        self.assertEqual(namespace["OPENCODE_EXHAUSTED_MODELS"], {"primary"})
        self.assertEqual(namespace["OPENCODE_MODEL_LIMITS"], {"primary": 123456})
        self.assertEqual(namespace["OPENCODE_LAST_USED_MODEL"], "fallback")
        self.assertEqual(namespace["OPENCODE_MODEL_ROTATION_INDEX"], 2)
        self.assertEqual(namespace["_opencode_text_model_candidates"](), ["third", "fallback"])


    def test_invalid_json_output_becomes_a_partial_triage_error(self):
        import subprocess
        from types import SimpleNamespace
        from unittest.mock import Mock

        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(
            cell["source"] for cell in notebook["cells"]
            if cell.get("id") == "rkb-opencode-runtime"
        ))
        tree = ast.parse(runtime)
        wanted = {
            "_opencode_text_model_candidates",
            "_advance_opencode_text_model",
            "_run_opencode_json",
        }
        helpers = [
            node for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name in wanted
        ]
        self.assertEqual({node.name for node in helpers}, wanted)
        calls = Mock(return_value=SimpleNamespace(
            returncode=0, stdout="provider returned no JSON", stderr=""
        ))
        fake_subprocess = SimpleNamespace(TimeoutExpired=subprocess.TimeoutExpired, run=calls)

        class FakeTriageUnavailable(RuntimeError):
            def __init__(self, reason, *, context=None, retry_after_ms=None):
                super().__init__(reason)
                self.reason = reason
                self.context = context
                self.retry_after_ms = retry_after_ms

        namespace = {
            "Path": Path,
            "subprocess": fake_subprocess,
            "OPENCODE_BIN": "opencode",
            "OPENCODE_MODEL": "primary",
            "OPENCODE_WORKDIR": ROOT,
            "OPENCODE_ENV": {},
            "OPENCODE_TIMEOUT_SECONDS": 180,
            "OPENCODE_TEXT_MODEL_POOL": ["primary"],
            "OPENCODE_MODEL_ROTATION_INDEX": 0,
            "OPENCODE_EXHAUSTED_MODELS": set(),
            "OPENCODE_MODEL_LIMITS": {},
            "OPENCODE_MODEL_USAGE": [],
            "OPENCODE_LAST_USED_MODEL": None,
            "TriageUnavailable": FakeTriageUnavailable,
            "VisionUnavailable": RuntimeError,
            "_opencode_provider_limit": lambda raw: (None, None),
            "parse_opencode_json_events": lambda raw: (_ for _ in ()).throw(
                ValueError("OpenCode output did not contain a JSON object")
            ),
        }
        exec(compile(ast.Module(body=helpers, type_ignores=[]), "invalid-json-triage", "exec"), namespace)

        with self.assertRaises(FakeTriageUnavailable) as raised:
            namespace["_run_opencode_json"]("post prompt", context="post 7302", task_type="post")

        self.assertEqual(raised.exception.reason, "invalid_json")
        self.assertEqual(raised.exception.context, "post 7302")
        self.assertEqual(calls.call_count, 1)
        self.assertEqual(
            [(row["model_id"], row["status"]) for row in namespace["OPENCODE_MODEL_USAGE"]],
            [("primary", "invalid_json")],
        )

if __name__ == "__main__":
    unittest.main()
, embedded), ["3aae0a0afa5bdf6b84bf93676e442d354ddd6069"])

    def test_notebook_records_explicit_opencode_dimensions_for_every_cli_attempt(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cells = {cell.get("id"): "".join(cell.get("source", [])) for cell in notebook["cells"]}
        runtime, cycle = cells["rkb-opencode-runtime"], cells["rkb-filter-and-opencode"]
        tree = ast.parse(runtime)
        run = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "_run_opencode_json")
        appends = [
            node for node in ast.walk(run)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
            and node.func.attr == "append" and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "OPENCODE_MODEL_USAGE"
        ]
        self.assertEqual(len(appends), 6)
        fields_by_call = [
            {key.value: value for key, value in zip(call.args[0].keys, call.args[0].values) if isinstance(key, ast.Constant)}
            for call in appends
        ]
        for fields in fields_by_call:
            self.assertTrue({"model_id", "task_type", "variant", "context", "status"} <= set(fields))
            self.assertIsNone(fields["variant"].value)
            self.assertEqual(fields["task_type"].id, "task_type")
        quota_rows = [fields for fields in fields_by_call if "retry_after_ms" in fields]
        self.assertEqual(len(quota_rows), 2)
        self.assertTrue(all(isinstance(row["retry_after_ms"], ast.Name) and row["retry_after_ms"].id == "retry_after_ms" for row in quota_rows))
        dispatches = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "_run_opencode_json"
        ]
        task_types = [
            next((keyword.value.value for keyword in call.keywords if keyword.arg == "task_type"), None)
            for call in dispatches
        ]
        self.assertCountEqual(task_types, ["post", "source", "vision", "rkb_evidence"])
        for task in ("post", "source", "vision", "rkb_evidence"):
            self.assertIn(f'row.get("task_type") == "{task}"', cycle)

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
        self.assertIn('store.mark_scanned(owner, post_id, published_at, "maybe_reviewed")', source)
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
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        self.assertIn("max_requests=80", cycle)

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
        self.assertIn('config.get("discovered_sources_per_run", 20)', cycle)
        self.assertIn('profile_samples=min(max(int(config.get("discovered_sources_per_run", 20)), 0), 20)', cycle)
        self.assertIn('crawler_decision_budget = min(max(int(config.get("discovered_sources_per_run", 20)), 0), 20)', cycle)
        self.assertIn('config.get("posts_per_source_per_run", 1)', cycle)
        self.assertIn('"members"', module)
        self.assertIn('"followers"', module)
        self.assertIn('"friends"', module)
        self.assertIn('"subscriptions"', module)
        self.assertIn('relations = ["members"]', module)
        self.assertIn("count=25", module)

    def test_opencode_runtime_disables_external_web_search_and_fetch(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        tree = ast.parse(runtime)
        config_assignment = next(
            node for node in tree.body
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "OPENCODE_TOOL_CONFIG" for target in node.targets)
        )
        config = ast.literal_eval(config_assignment.value)
        self.assertIs(config["websearch"], False)
        self.assertEqual(config["permissions"], [
            {"action": "webfetch", "resource": "*", "effect": "deny"},
        ])
        self.assertEqual(config["policies"], [
            {"action": "websearch.use", "resource": "*", "effect": "deny"},
            {"action": "tool.use", "resource": "websearch:*", "effect": "deny"},
            {"action": "tool.use", "resource": "webfetch:*", "effect": "deny"},
        ])
        self.assertIn('OPENCODE_CONFIG_DIR = Path(OPENCODE_ENV["OPENCODE_CONFIG_DIR"])', runtime)
        self.assertIn('"OPENCODE_CONFIG_DIR": str(OPENCODE_HOME / ".config" / "opencode")', runtime)
        self.assertIn('if key.startswith("OPENCODE_"):', runtime)
        write_config = '(OPENCODE_CONFIG_DIR / "opencode.json").write_text('
        self.assertIn(write_config, runtime)
        self.assertLess(runtime.index(write_config), runtime.index("install_result = subprocess.run("))
        run_start = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "_run_opencode_json")
        run_call = next(
            node for node in ast.walk(run_start)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "subprocess"
            and node.func.attr == "run"
            and any(keyword.arg == "env" for keyword in node.keywords)
        )
        env_arg = next(keyword.value for keyword in run_call.keywords if keyword.arg == "env")
        self.assertEqual(ast.unparse(env_arg), "dict(OPENCODE_ENV or {})")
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

    def test_commercial_workshops_and_public_events_are_not_intrusive_by_default(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        self.assertIn("Не ставь social_fit=intrusive только потому", runtime)
        self.assertIn("анонсирует мастер-класс, экскурсию или публичное мероприятие", runtime)
        self.assertIn("исторической релевантности и commentability", runtime)

    def test_rkb_screen_runs_after_optional_visual_refinement(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        self.assertIn('result["rkb_screening"] = run_opencode_rkb_screening(post, result)', cycle)
        self.assertIn('refined["rkb_queries"] = list(result.get("rkb_queries") or [])', cycle)



class OpenCodeInvalidPostOutputTests(unittest.TestCase):
    def test_invalid_regional_relevance_is_recorded_as_a_partial_triage_error(self):
        from typing import Any, Mapping

        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(
            cell["source"] for cell in notebook["cells"]
            if cell.get("id") == "rkb-opencode-runtime"
        ))
        module = embedded_source("VK_MONITOR_SOURCE")

        module_tree = ast.parse(module)
        validator = next(
            node for node in module_tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "validate_opencode_triage"
        )
        unavailable = next(
            node for node in module_tree.body
            if isinstance(node, ast.ClassDef) and node.name == "TriageUnavailable"
        )
        namespace = {"Any": Any, "Mapping": Mapping}
        exec(compile(
            ast.Module(body=[unavailable, validator], type_ignores=[]),
            "vk-triage-validation", "exec",
        ), namespace)

        calls = {"inference": 0}
        invalid_model_result = {
            "post_id": 7301,
            "decision": "keep",
            "history_relevance": "strong",
            "regional_relevance": "not-a-supported-region",
        }

        def fake_inference(prompt, *, context, task_type):
            calls["inference"] += 1
            self.assertEqual(context, "post 7301")
            self.assertEqual(task_type, "post")
            return invalid_model_result

        runtime_tree = ast.parse(runtime)
        post_triage = next(
            node for node in runtime_tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "run_opencode_post_triage"
        )
        namespace.update({
            "json": json,
            "_attachment_references": lambda attachments: [],
            "_copy_history_context": lambda post: [],
            "_run_opencode_json": fake_inference,
            "OPENCODE_LAST_USED_MODEL": "opencode/test-free",
            "OPENCODE_MODEL": "opencode/primary-free",
        })
        exec(compile(
            ast.Module(body=[post_triage], type_ignores=[]),
            "opencode-post-triage", "exec",
        ), namespace)

        with self.assertRaises(namespace["TriageUnavailable"]) as raised:
            namespace["run_opencode_post_triage"](
                {"id": 7301, "date": 1, "text": "A historical local post", "attachments": []},
                source_title="test source",
                source_type="community",
                source_region_context="Kaliningrad Oblast",
            )

        self.assertEqual(raised.exception.reason, "opencode_invalid_output")
        self.assertEqual(
            raised.exception.context,
            "post 7301; model=opencode/test-free; OpenCode regional_relevance is invalid",
        )
        self.assertEqual(calls["inference"], 1)



    def test_monitor_cell_is_line_split_and_defines_run_result_before_claim_cell(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        cycle = next(cell for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode")
        source_lines = cycle.get("source", [])
        self.assertGreater(len(source_lines), 250)
        self.assertTrue(all(line.endswith("\n") for line in source_lines[:-1]))
        source = "".join(source_lines)
        tree = ast.parse(source)
        assignments = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "run_result" for target in node.targets)
        ]
        self.assertGreaterEqual(len(assignments), 2)
        self.assertIn("run_preview_cycle(", source)
        self.assertIn("run_result = {", source)
        preview = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-preview-output"))
        self.assertIn('run_result["run_id"]', preview)
        self.assertIn("max_requests=80", source)

    def test_opencode_text_timeout_advances_to_next_model_without_retrying_same_context(self):
        import subprocess
        from types import SimpleNamespace
        from unittest.mock import Mock

        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        tree = ast.parse(runtime)
        wanted = {
            "_opencode_text_model_candidates",
            "_advance_opencode_text_model",
            "_run_opencode_json",
        }
        helpers = [
            node for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name in wanted
        ]
        self.assertEqual({node.name for node in helpers}, wanted)

        calls = Mock(side_effect=[
            subprocess.TimeoutExpired(cmd=["opencode"], timeout=180),
            SimpleNamespace(returncode=0, stdout="{}", stderr=""),
        ])
        fake_subprocess = SimpleNamespace(TimeoutExpired=subprocess.TimeoutExpired, run=calls)

        class FakeTriageUnavailable(RuntimeError):
            def __init__(self, reason, *, context=None, retry_after_ms=None):
                super().__init__(reason)
                self.reason = reason
                self.context = context
                self.retry_after_ms = retry_after_ms

        namespace = {
            "Path": Path,
            "subprocess": fake_subprocess,
            "OPENCODE_BIN": "opencode",
            "OPENCODE_MODEL": "primary",
            "OPENCODE_WORKDIR": ROOT,
            "OPENCODE_ENV": {},
            "OPENCODE_TIMEOUT_SECONDS": 180,
            "OPENCODE_TEXT_MODEL_POOL": ["primary", "fallback"],
            "OPENCODE_MODEL_ROTATION_INDEX": 0,
            "OPENCODE_EXHAUSTED_MODELS": set(),
            "OPENCODE_MODEL_LIMITS": {},
            "OPENCODE_MODEL_USAGE": [],
            "OPENCODE_LAST_USED_MODEL": None,
            "TriageUnavailable": FakeTriageUnavailable,
            "VisionUnavailable": RuntimeError,
            "_opencode_provider_limit": lambda raw: (None, None),
            "parse_opencode_json_events": lambda raw: {"decision": "review"},
        }
        exec(compile(ast.Module(body=helpers, type_ignores=[]), "opencode-timeout-fallback", "exec"), namespace)

        result = namespace["_run_opencode_json"]("source prompt", context="new source 1", task_type="source")

        self.assertEqual(result, {"decision": "review"})
        self.assertEqual(calls.call_count, 2)
        self.assertEqual(calls.call_args_list[0].args[0][calls.call_args_list[0].args[0].index("--model") + 1], "primary")
        self.assertEqual(calls.call_args_list[1].args[0][calls.call_args_list[1].args[0].index("--model") + 1], "fallback")
        self.assertEqual(
            [(row["model_id"], row["status"]) for row in namespace["OPENCODE_MODEL_USAGE"]],
            [("primary", "timeout"), ("fallback", "inference_ok")],
        )
        self.assertEqual(namespace["OPENCODE_LAST_USED_MODEL"], "fallback")
        self.assertEqual(namespace["OPENCODE_MODEL_ROTATION_INDEX"], 0)

    def test_opencode_runner_round_robins_all_eight_configured_text_models(self):
        import subprocess
        from types import SimpleNamespace
        from unittest.mock import Mock

        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        tree = ast.parse(runtime)

        primary_assignment = next(
            node for node in ast.walk(tree)
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "OPENCODE_MODEL" for target in node.targets)
            and 'config.get("opencode_primary_text_model")' in ast.get_source_segment(runtime, node)
        )
        alternatives_assignment = next(
            node for node in ast.walk(tree)
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "VERIFIED_FREE_TEXT_MODELS" for target in node.targets)
        )
        pool_assignment = next(
            node for node in ast.walk(tree)
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "OPENCODE_TEXT_MODEL_POOL" for target in node.targets)
        )
        wanted = {
            "_opencode_text_model_candidates",
            "_advance_opencode_text_model",
            "_run_opencode_json",
        }
        helpers = [
            node for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name in wanted
        ]
        self.assertEqual({node.name for node in helpers}, wanted)

        calls = Mock(side_effect=[
            SimpleNamespace(returncode=0, stdout='{"decision":"keep"}', stderr="")
            for _ in range(8)
        ])
        fake_subprocess = SimpleNamespace(TimeoutExpired=subprocess.TimeoutExpired, run=calls)
        namespace = {
            "config": {"opencode_primary_text_model": "opencode/big-pickle"},
            "Path": Path,
            "subprocess": fake_subprocess,
            "OPENCODE_BIN": "opencode",
            "OPENCODE_WORKDIR": ROOT,
            "OPENCODE_ENV": {},
            "OPENCODE_TIMEOUT_SECONDS": 180,
            "OPENCODE_MODEL_USAGE": [],
            "OPENCODE_EXHAUSTED_MODELS": set(),
            "OPENCODE_MODEL_LIMITS": {},
            "OPENCODE_LAST_USED_MODEL": None,
            "OPENCODE_MODEL_ROTATION_INDEX": 0,
            "TriageUnavailable": RuntimeError,
            "VisionUnavailable": RuntimeError,
            "_opencode_provider_limit": lambda raw: (None, None),
            "parse_opencode_json_events": lambda raw: {"decision": "keep"},
        }
        assignments_and_helpers = [
            primary_assignment, alternatives_assignment, pool_assignment, *helpers
        ]
        exec(
            compile(ast.Module(body=assignments_and_helpers, type_ignores=[]), "eight-model-round-robin", "exec"),
            namespace,
        )

        pool = namespace["OPENCODE_TEXT_MODEL_POOL"]
        self.assertEqual(len(pool), 8)
        results = [
            namespace["_run_opencode_json"]("source prompt", context=f"new source {index}", task_type="source")
            for index in range(8)
        ]
        called_models = [
            call.args[0][call.args[0].index("--model") + 1]
            for call in calls.call_args_list
        ]
        self.assertEqual(results, [{"decision": "keep"}] * 8)
        self.assertEqual(called_models, pool)
        self.assertEqual(
            [(row["model_id"], row["status"]) for row in namespace["OPENCODE_MODEL_USAGE"]],
            [(model_id, "inference_ok") for model_id in pool],
        )
        self.assertEqual(namespace["OPENCODE_MODEL_ROTATION_INDEX"], 0)
        self.assertEqual(namespace["OPENCODE_LAST_USED_MODEL"], pool[-1])
        self.assertEqual(namespace["OPENCODE_EXHAUSTED_MODELS"], set())


    def test_opencode_text_models_rotate_and_skip_a_model_after_its_own_free_limit(self):
        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        tree = ast.parse(runtime)
        helpers = [
            node for node in tree.body
            if isinstance(node, ast.FunctionDef)
            and node.name in {"_opencode_text_model_candidates", "_advance_opencode_text_model"}
        ]
        self.assertEqual({node.name for node in helpers}, {"_opencode_text_model_candidates", "_advance_opencode_text_model"})
        namespace = {
            "OPENCODE_TEXT_MODEL_POOL": ["m1", "m2", "m3"],
            "OPENCODE_MODEL_ROTATION_INDEX": 0,
            "OPENCODE_EXHAUSTED_MODELS": set(),
        }
        exec(compile(ast.Module(body=helpers, type_ignores=[]), "model-rotation", "exec"), namespace)
        candidates = namespace["_opencode_text_model_candidates"]
        advance = namespace["_advance_opencode_text_model"]
        self.assertEqual(candidates(), ["m1", "m2", "m3"])
        advance("m1")
        self.assertEqual(candidates(), ["m2", "m3", "m1"])
        namespace["OPENCODE_EXHAUSTED_MODELS"].add("m2")
        advance("m2")
        self.assertEqual(candidates(), ["m3", "m1"])
        self.assertIn("candidate_models = _opencode_text_model_candidates()", runtime)
        self.assertEqual(runtime.count("_advance_opencode_text_model(candidate_model)"), 4)
        cycle = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-filter-and-opencode"))
        self.assertIn('"opencode_text_model_pool_ids": list(OPENCODE_TEXT_MODEL_POOL)', cycle)



    def test_opencode_provider_free_limit_exhausts_only_one_text_model_and_falls_back(self):
        import subprocess
        from types import SimpleNamespace
        from unittest.mock import Mock

        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(cell["source"] for cell in notebook["cells"] if cell.get("id") == "rkb-opencode-runtime"))
        tree = ast.parse(runtime)
        wanted = {
            "_opencode_text_model_candidates",
            "_advance_opencode_text_model",
            "_run_opencode_json",
        }
        helpers = [
            node for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name in wanted
        ]
        self.assertEqual({node.name for node in helpers}, wanted)

        calls = Mock(side_effect=[
            SimpleNamespace(returncode=0, stdout='{"error":"provider.free-limit"}', stderr=""),
            SimpleNamespace(returncode=0, stdout='{"decision":"keep"}', stderr=""),
        ])
        fake_subprocess = SimpleNamespace(TimeoutExpired=subprocess.TimeoutExpired, run=calls)

        class FakeTriageUnavailable(RuntimeError):
            def __init__(self, reason, *, context=None, retry_after_ms=None):
                super().__init__(reason)
                self.reason = reason
                self.context = context
                self.retry_after_ms = retry_after_ms

        namespace = {
            "Path": Path,
            "subprocess": fake_subprocess,
            "OPENCODE_BIN": "opencode",
            "OPENCODE_MODEL": "primary",
            "OPENCODE_WORKDIR": ROOT,
            "OPENCODE_ENV": {},
            "OPENCODE_TIMEOUT_SECONDS": 180,
            "OPENCODE_TEXT_MODEL_POOL": ["primary", "fallback", "third"],
            "OPENCODE_MODEL_ROTATION_INDEX": 0,
            "OPENCODE_EXHAUSTED_MODELS": set(),
            "OPENCODE_MODEL_LIMITS": {},
            "OPENCODE_MODEL_USAGE": [],
            "OPENCODE_LAST_USED_MODEL": None,
            "TriageUnavailable": FakeTriageUnavailable,
            "VisionUnavailable": RuntimeError,
            "_opencode_provider_limit": lambda raw: (
                ("provider_free_limit", 123456) if "provider.free-limit" in raw else (None, None)
            ),
            "parse_opencode_json_events": lambda raw: {"decision": "keep"},
        }
        exec(compile(ast.Module(body=helpers, type_ignores=[]), "provider-free-limit-fallback", "exec"), namespace)

        result = namespace["_run_opencode_json"]("source prompt", context="new source 101", task_type="source")

        model_args = [
            call.args[0][call.args[0].index("--model") + 1]
            for call in calls.call_args_list
        ]
        self.assertEqual(result, {"decision": "keep"})
        self.assertEqual(model_args, ["primary", "fallback"])
        self.assertEqual(calls.call_count, 2)
        self.assertEqual(
            [(row["model_id"], row["status"]) for row in namespace["OPENCODE_MODEL_USAGE"]],
            [("primary", "provider_free_limit"), ("fallback", "inference_ok")],
        )
        self.assertEqual(namespace["OPENCODE_EXHAUSTED_MODELS"], {"primary"})
        self.assertEqual(namespace["OPENCODE_MODEL_LIMITS"], {"primary": 123456})
        self.assertEqual(namespace["OPENCODE_LAST_USED_MODEL"], "fallback")
        self.assertEqual(namespace["OPENCODE_MODEL_ROTATION_INDEX"], 2)
        self.assertEqual(namespace["_opencode_text_model_candidates"](), ["third", "fallback"])


    def test_invalid_json_output_becomes_a_partial_triage_error(self):
        import subprocess
        from types import SimpleNamespace
        from unittest.mock import Mock

        notebook = json.loads((ROOT / "notebooks/vk-monitor-prototype.ipynb").read_text(encoding="utf-8"))
        runtime = "".join(next(
            cell["source"] for cell in notebook["cells"]
            if cell.get("id") == "rkb-opencode-runtime"
        ))
        tree = ast.parse(runtime)
        wanted = {
            "_opencode_text_model_candidates",
            "_advance_opencode_text_model",
            "_run_opencode_json",
        }
        helpers = [
            node for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name in wanted
        ]
        self.assertEqual({node.name for node in helpers}, wanted)
        calls = Mock(return_value=SimpleNamespace(
            returncode=0, stdout="provider returned no JSON", stderr=""
        ))
        fake_subprocess = SimpleNamespace(TimeoutExpired=subprocess.TimeoutExpired, run=calls)

        class FakeTriageUnavailable(RuntimeError):
            def __init__(self, reason, *, context=None, retry_after_ms=None):
                super().__init__(reason)
                self.reason = reason
                self.context = context
                self.retry_after_ms = retry_after_ms

        namespace = {
            "Path": Path,
            "subprocess": fake_subprocess,
            "OPENCODE_BIN": "opencode",
            "OPENCODE_MODEL": "primary",
            "OPENCODE_WORKDIR": ROOT,
            "OPENCODE_ENV": {},
            "OPENCODE_TIMEOUT_SECONDS": 180,
            "OPENCODE_TEXT_MODEL_POOL": ["primary"],
            "OPENCODE_MODEL_ROTATION_INDEX": 0,
            "OPENCODE_EXHAUSTED_MODELS": set(),
            "OPENCODE_MODEL_LIMITS": {},
            "OPENCODE_MODEL_USAGE": [],
            "OPENCODE_LAST_USED_MODEL": None,
            "TriageUnavailable": FakeTriageUnavailable,
            "VisionUnavailable": RuntimeError,
            "_opencode_provider_limit": lambda raw: (None, None),
            "parse_opencode_json_events": lambda raw: (_ for _ in ()).throw(
                ValueError("OpenCode output did not contain a JSON object")
            ),
        }
        exec(compile(ast.Module(body=helpers, type_ignores=[]), "invalid-json-triage", "exec"), namespace)

        with self.assertRaises(FakeTriageUnavailable) as raised:
            namespace["_run_opencode_json"]("post prompt", context="post 7302", task_type="post")

        self.assertEqual(raised.exception.reason, "invalid_json")
        self.assertEqual(raised.exception.context, "post 7302")
        self.assertEqual(calls.call_count, 1)
        self.assertEqual(
            [(row["model_id"], row["status"]) for row in namespace["OPENCODE_MODEL_USAGE"]],
            [("primary", "invalid_json")],
        )

if __name__ == "__main__":
    unittest.main()
