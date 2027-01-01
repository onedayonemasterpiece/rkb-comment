"""Pure, deterministic owner-facing funnel derivation from existing Main evidence."""
import json


def _num(data, key):
    value = data.get(key) if isinstance(data, dict) else None
    return value if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def _sum(data):
    return sum(data.values()) if isinstance(data, dict) else None


def _pick(data, keys):
    return {key: data[key] for key in keys if key in data}


def _weighted(rows, getter):
    result = {}
    for row in rows if isinstance(rows, list) else ():
        value = getter(row)
        if value is not None:
            weight = row.get("count", 1) if isinstance(row, dict) else 1
            result[value] = result.get(value, 0) + (weight if isinstance(weight, int) else 1)
    return result


def _stage(key, name, inputs, outputs, denominator, status, reasons, refs, details=None):
    return {"id": key, "name": name, "input_count": inputs, "output_count": outputs, "denominator": denominator,
            "denominator_status": "known" if denominator is not None else "unknown", "status": status,
            "reason_buckets": reasons, "evidence_refs": refs, "details": details or {}}


def _history_metrics(row):
    if not isinstance(row, dict):
        return None
    value = row.get("metrics")
    if isinstance(value, dict):
        return value
    try:
        value = json.loads(row.get("metrics_json", ""))
        return value if isinstance(value, dict) else None
    except (TypeError, ValueError):
        return None


def build_pipeline_funnel_report(receipt, audit, history_rows=(), outbox=None, checkpoint_metadata=None):
    """Build ten separately-grained stages; missing evidence remains UNKNOWN."""
    receipt = receipt if isinstance(receipt, dict) else {}
    audit = audit if isinstance(audit, dict) else {}
    m = receipt.get("metrics") if isinstance(receipt.get("metrics"), dict) else {}
    summary = audit.get("summary") if isinstance(audit.get("summary"), dict) else {}
    posts, sources = audit.get("posts", []), audit.get("source_samples", [])
    posts = posts if isinstance(posts, list) else []
    sources = sources if isinstance(sources, list) else []
    decisions = summary.get("post_decision_counts")
    if not isinstance(decisions, dict):
        decisions = _weighted(posts, lambda r: (r.get("opencode") or {}).get("decision") if isinstance(r, dict) else None)
    by_type = summary.get("source_decision_counts_by_type")
    if not isinstance(by_type, dict):
        by_type = {}
        for r in sources:
            kind, decision = r.get("source_type", "unknown"), (r.get("opencode") or {}).get("decision")
            if decision is not None:
                b = by_type.setdefault(kind, {}); b[decision] = b.get(decision, 0) + 1
    post_n = _num(summary, "post_count")
    if post_n is None and posts:
        post_n = sum(r.get("count", 1) for r in posts if isinstance(r, dict))
    source_n = _num(summary, "source_sample_count")
    if source_n is None and sources: source_n = len(sources)
    post_reasons = _weighted(posts, lambda r: (r.get("opencode") or {}).get("reason") if isinstance(r, dict) else None)
    prefilter_buckets = _weighted(posts, lambda r: (r.get("deterministic_prefilter") or {}).get("bucket") if isinstance(r, dict) else None)
    screening = m.get("rkb_screening_status_counts")
    if not isinstance(screening, dict):
        screening = _weighted(posts, lambda r: ((r.get("opencode") or {}).get("rkb_screening") or {}).get("status") if isinstance(r, dict) else None)
    else: screening = dict(screening)
    source_decisions = {}
    for bucket in by_type.values():
        for key, value in bucket.items(): source_decisions[key] = source_decisions.get(key, 0) + value
    source_out = _sum(source_decisions)
    explicit_excludes = _num(m, "opencode_decision_excluded")
    if explicit_excludes is None: explicit_excludes = decisions.get("exclude")
    if explicit_excludes is None and post_n is not None and _sum(decisions) == post_n: explicit_excludes = 0
    qkeys = (("candidate_queue_pending_before", "after_reconciliation_before_monitor_work"),
             ("candidate_queue_pending_after", "after_enqueue_before_separate_claim_cell"),
             ("candidate_queue_pending_after_claim", "after_separate_claim_cell"))
    queue = [{"phase": phase, "count": m[key], "evidence_key": key} for key, phase in qkeys if isinstance(m.get(key), int)]
    model_rows = m.get("opencode_model_usage"); model_rows = model_rows if isinstance(model_rows, list) else []
    model_status = _weighted(model_rows, lambda r: r.get("status") if isinstance(r, dict) else None)
    model_tasks = _weighted(model_rows, lambda r: r.get("task_type") if isinstance(r, dict) else None)
    grouped = {}
    for r in model_rows:
        if isinstance(r, dict):
            model = r.get("model_id"); provider = r.get("provider") or (model.split("/", 1)[0] if isinstance(model, str) and "/" in model else None)
            k = (provider, model, r.get("variant"), r.get("task_type"), r.get("status"))
            grouped[k] = grouped.get(k, 0) + (r.get("count", 1) if isinstance(r.get("count", 1), int) else 1)
    models = [{"provider": k[0], "model_id": k[1], "variant": k[2], "task_type": k[3], "status": k[4], "attempts": v}
              for k, v in sorted(grouped.items(), key=lambda x: tuple("" if y is None else str(y) for y in x[0]))]
    configured = _num(m, "guide_registry_sources_configured")
    c_types = {"community": _num(m, "guide_registry_communities_configured"), "profile": _num(m, "guide_registry_profiles_configured")}
    before = {"community": _num(m, "monitored_communities_total"), "profile": _num(m, "monitored_profiles_total")}
    after = {"community": _num(m, "monitored_communities_total_after"), "profile": _num(m, "monitored_profiles_total_after")}
    rin = sum(before.values()) if all(v is not None for v in before.values()) else None
    rout = sum(after.values()) if all(v is not None for v in after.values()) else None
    selected_parts = [_num(m, "monitor_communities_selected"), _num(m, "monitor_profiles_selected")]
    scanned_parts = [_num(m, "monitor_communities_scanned"), _num(m, "monitor_profiles_scanned")]
    selected = sum(selected_parts) if all(v is not None for v in selected_parts) else None
    scanned = sum(scanned_parts) if all(v is not None for v in scanned_parts) else None
    attempts = _num(m, "opencode_model_request_attempts")
    if attempts is None and model_rows: attempts = sum(r.get("count", 1) for r in model_rows if isinstance(r, dict))
    successes = _num(m, "opencode_model_successful_requests")
    if successes is None: successes = model_status.get("inference_ok")
    refs = {"receipt": {"artifact": "run-receipt.json", "run_id": receipt.get("run_id")},
            "audit": {"artifact": "triage-audit.json", "run_id": audit.get("run_id", receipt.get("run_id"))}}
    meta = checkpoint_metadata if isinstance(checkpoint_metadata, dict) else {}
    refs["source"] = {k: meta[k] for k in ("notebook_blob", "notebook_sha256", "commit_sha") if k in meta}
    refs["receipt"].update({k: meta[k] for k in ("receipt_sha256", "receipt_bytes") if k in meta})
    refs["audit"].update({k: meta[k] for k in ("audit_sha256", "audit_bytes") if k in meta})
    refs["checkpoint"] = _pick(meta, ("checkpoint_sha256", "checkpoint_bytes", "checkpoint_file"))
    if outbox is not None: refs["outbox"] = {"artifact": "outbox", "provided": True}
    rr, ar = ["run-receipt.json"], ["triage-audit.json"]
    calls = _num(m, "rkb_native_tool_call_count")
    integration = receipt.get("rkb_native_tool_integration_status", m.get("rkb_native_tool_integration_test_status"))
    rkb_status = integration if integration in ("failed", "partial", "unavailable") else ("partial" if calls else "not_reached")
    pg = {k: m[k] for k in ("rkb_pg_cli_batch_status", "rkb_pg_cli_batch_query_count", "rkb_pg_cli_batch_response_count",
         "rkb_pg_cli_batch_evidence_count", "rkb_pg_cli_batch_result_incomplete", "rkb_pg_cli_batch_limitation") if k in m}
    blocked = [v for k in ("monitor_communities_blocked", "monitor_profiles_blocked") if (v := _num(m, k)) is not None]
    stages = [
        _stage("sources", "Configured and discovered sources", configured, _num(m, "new_sources_discovered"), configured, "complete" if configured is not None and _num(m, "new_sources_discovered") is not None else "unknown", {}, rr, {"configured_by_type": c_types, "discovery_pages": _num(m, "discovery_pages"), "crawler_pool": {"communities": [_num(m, "crawler_communities_total"), _num(m, "crawler_communities_total_after")], "profiles": [_num(m, "crawler_profiles_total"), _num(m, "crawler_profiles_total_after")]}}),
        _stage("source_triage", "Crawler and source triage", source_n, source_out, source_n, "complete" if source_n is not None and source_out == source_n else "unknown", source_decisions, ar + ["triage-audit.json#/summary/source_decision_counts_by_type"], {"decisions_by_source_type": by_type, "community_attempts": _num(m, "crawler_community_sample_attempts"), "profile_attempts": _num(m, "crawler_profile_sample_attempts"), "sample_posts_fetched": _num(m, "crawler_sample_posts_fetched"), "source_counters": _pick(m, ("crawler_community_sources_blocked", "crawler_community_sources_included", "crawler_community_sources_reviewed", "crawler_community_sources_excluded", "crawler_profile_sources_blocked", "crawler_profile_sources_included", "crawler_profile_sources_reviewed", "crawler_profile_sources_excluded", "crawler_communities_pending_before", "crawler_communities_pending_after", "crawler_profiles_pending_before", "crawler_profiles_pending_after", "crawler_communities_review_pending_before", "crawler_communities_review_pending_after", "crawler_profiles_review_pending_before", "crawler_profiles_review_pending_after"))}),
        _stage("roster", "Monitored roster", rin, rout, rin, "complete" if rin is not None and rout is not None else "unknown", {}, rr + ["run-receipt.json#/metrics/monitored_*_total"], {"by_type": {k: {"before": before[k], "after": after[k], "delta": after[k] - before[k] if before[k] is not None and after[k] is not None else None} for k in before}}),
        _stage("wall", "Wall acquisition", selected, _num(m, "new_posts_seen"), selected, "complete" if selected is not None and scanned is not None and _num(m, "wall_items_fetched") is not None else "unknown", {"blocked": sum(blocked)} if blocked else {}, rr + ["run-receipt.json#/metrics/wall_*"], {"selected_by_type": dict(zip(("community", "profile"), selected_parts)), "scanned_by_type": dict(zip(("community", "profile"), scanned_parts)), "sources_scanned": scanned, "pages": _num(m, "wall_pages"), "items_fetched": _num(m, "wall_items_fetched"), "items_skipped": _num(m, "wall_items_skipped"), "wall_metrics": _pick(m, ("posts_rechecked", "retry_posts_fetched", "retry_posts_missing", "pending_new_posts_fetched", "pending_new_posts_missing", "pending_new_posts_deferred", "pending_new_posts_resumed"))}),
        _stage("prefilter", "Primary prefilter", _num(m, "new_posts_seen"), _num(m, "prefilter_passed"), _num(m, "new_posts_seen"), "complete" if _num(m, "prefilter_passed") is not None and _num(m, "prefilter_excluded") is not None else "unknown", {"explicit_excluded": _num(m, "prefilter_excluded")} if _num(m, "prefilter_excluded") is not None else {}, rr + ["run-receipt.json#/metrics/prefilter_*"], {"passed": _num(m, "prefilter_passed"), "excluded": _num(m, "prefilter_excluded"), "deterministic_buckets": prefilter_buckets}),
        _stage("inference", "Inference by provider, model, variant and task", attempts, successes, attempts, "partial" if attempts is not None and successes is not None and successes < attempts else "complete" if attempts is not None and successes is not None else "unknown", model_status, rr + ["run-receipt.json#/metrics/opencode_model_usage"], {"logical_posts": post_n, "post_attempts": _num(m, "opencode_post_model_request_attempts"), "source_attempts": _num(m, "opencode_source_model_request_attempts"), "attempts_by_task": model_tasks, "model_breakdown": models}),
        _stage("rkb_evidence", "Model-originated RKB calls and provenance", post_n, calls, post_n, rkb_status, {}, rr + ["run-receipt.json#/rkb_native_tool_integration"], {"planned_queries": _num(m, "rkb_queries_planned"), "model_request_attempts": _num(m, "opencode_rkb_model_request_attempts"), "evidence_count": _num(m, "rkb_native_tool_evidence_count"), "integration_test_status": integration, "native_receipt_refs": _pick(receipt, ("rkb_native_tool_receipt_file", "rkb_native_tool_receipts_file", "rkb_native_tool_integration")), "native_dataset_slugs": _pick(m, ("rkb_native_tool_dataset_slugs",)), "diagnostic_pg_batch": pg}),
        _stage("screening", "Screening, shortlist and candidate persistence", post_n, _num(m, "shortlisted_posts_saved"), post_n, "unavailable" if screening.get("unavailable") == post_n and post_n is not None else "partial" if decisions else "unknown", post_reasons, ar + ["triage-audit.json#/summary/post_decision_counts"] + rr, {"post_decision_counts": decisions, "explicit_exclude_count": explicit_excludes, "legacy_non_promotion_disposition_count": _num(m, "opencode_excluded"), "rkb_screening_status_counts": screening, "candidate_rows_enqueued": _num(m, "candidate_rows_enqueued"), "candidate_count": receipt.get("candidate_count"), "claimed_in_run": _num(m, "candidate_queue_claimed_in_run"), "claim_status": m.get("candidate_queue_claim_status"), "queue_pending_snapshots": queue, "expired_claim_rows": {"count": None, "denominator": None, "status": "unknown", "evidence_ref": "run-receipt.json"}}),
        _stage("draft_pairs", "POST to COMMENT-DRAFT pairs", None, None, None, "not_implemented", {}, ["producer:not_implemented"]),
        _stage("publication", "VK publication", None, None, None, "not_reached", {}, ["producer:not_implemented"], {"comments_or_posts_sent": m.get("comments_or_posts_sent") if "comments_or_posts_sent" in m else None}),
    ]
    history = list(history_rows or ())
    if history: refs["history"] = {"source": "supplied_existing_run_history", "sample_size": len(history)}
    completed = [r for r in history if isinstance(r, dict) and r.get("status") == "complete"]
    deltas = {}
    if len(completed) >= 2 and (previous := _history_metrics(completed[-1])) is not None:
        keys = ("guide_registry_communities_configured", "guide_registry_profiles_configured", "monitored_communities_total_after", "monitored_profiles_total_after", "new_posts_seen", "prefilter_passed", "prefilter_excluded", "opencode_model_request_attempts", "opencode_model_successful_requests", "rkb_native_tool_call_count", "shortlisted_posts_saved")
        for key in keys:
            now, before_value = _num(m, key), _num(previous, key)
            if now is not None and before_value is not None: deltas[key] = {"current": now, "previous": before_value, "delta": now - before_value}
    return {"schema": "rkb.pipeline-funnel.v1", "run": {"run_id": receipt.get("run_id"), "cycle_status": receipt.get("status")}, "evidence": refs, "stages": stages, "trends": {"status": "available" if deltas else "unknown", "sample_size": len(history), "completed_sample_size": len(completed), "deltas_vs_previous_completed_run": deltas}}


def render_pipeline_funnel_markdown(report):
    """Render a stable Markdown view without turning missing evidence into zero."""
    run, trends = report.get("run", {}), report.get("trends", {})
    lines = ["# Pipeline funnel", "", f"Run: {run.get('run_id') or 'UNKNOWN'}", f"Outer cycle status: {run.get('cycle_status') or 'UNKNOWN'}", f"Trend: {trends.get('status', 'unknown').upper()} (history sample size: {trends.get('sample_size', 0)})", "", "| Stage | Status | Input | Output | Denominator |", "|---|---:|---:|---:|---:|"]
    for s in report.get("stages", []):
        show = lambda v: "UNKNOWN" if v is None else str(v)
        lines.append(f"| {s['name']} | {s['status']} | {show(s.get('input_count'))} | {show(s.get('output_count'))} | {show(s.get('denominator'))} |")
        if s.get("details"): lines.append(f"  - details: {json.dumps(s['details'], ensure_ascii=False, sort_keys=True)}")
        if s.get("reason_buckets"): lines.append(f"  - reason_buckets: {json.dumps(s['reason_buckets'], ensure_ascii=False, sort_keys=True)}")
    lines.extend(["", "Evidence:"])
    lines.extend(f"- {k}: {json.dumps(v, ensure_ascii=False, sort_keys=True)}" for k, v in report.get("evidence", {}).items())
    return "\n".join(lines) + "\n"
