"""Offline discriminator for the exact Main /62 funnel reconciliation."""
import json
from pathlib import Path

from scripts.production.rkb_pipeline_funnel import (
    build_pipeline_funnel_report,
    render_pipeline_funnel_markdown,
)


def test_main_v62_funnel_preserves_grains_phases_and_unknowns():
    fixture = json.loads((Path(__file__).parent / "fixtures" / "rkb_main_v62_pipeline_funnel.json").read_text())
    report = build_pipeline_funnel_report(
        fixture["receipt"], fixture["audit"], checkpoint_metadata=fixture["source"]
    )
    again = build_pipeline_funnel_report(
        fixture["receipt"], fixture["audit"], checkpoint_metadata=fixture["source"]
    )
    assert report == again
    json.dumps(report)

    stages = {stage["id"]: stage for stage in report["stages"]}
    screened = stages["screening"]["details"]
    assert screened["post_decision_counts"] == {"review": 28}
    assert screened["explicit_exclude_count"] == 0
    assert screened["legacy_non_promotion_disposition_count"] == 28
    assert stages["screening"]["reason_buckets"] == {"opencode_provider_unavailable": 28}

    inference = stages["inference"]
    assert inference["input_count"] == inference["denominator"] == 49
    assert inference["output_count"] == 8
    assert inference["reason_buckets"] == {
        "inference_ok": 8, "provider_free_limit": 1, "inference_error": 40
    }
    assert {row["task_type"] for row in inference["details"]["model_breakdown"]} == {"source", "post"}

    snapshots = screened["queue_pending_snapshots"]
    assert [(row["phase"], row["count"]) for row in snapshots] == [
        ("after_reconciliation_before_monitor_work", 50),
        ("after_enqueue_before_separate_claim_cell", 50),
        ("after_separate_claim_cell", 67),
    ]
    assert screened["claimed_in_run"] == 0
    expired = screened["expired_claim_rows"]
    assert expired == {
        "count": None, "denominator": None, "status": "unknown", "evidence_ref": "run-receipt.json"
    }

    rkb = stages["rkb_evidence"]
    assert rkb["status"] == "failed"
    assert rkb["output_count"] == 0
    assert rkb["details"]["diagnostic_pg_batch"]["rkb_pg_cli_batch_status"] == "partial"
    assert rkb["details"]["diagnostic_pg_batch"]["rkb_pg_cli_batch_query_count"] == 3
    assert stages["sources"]["details"]["configured_by_type"] == {"community": 110, "profile": 99}
    assert set(stages["source_triage"]["details"]["decisions_by_source_type"]) == {"community", "profile"}

    drafts, publication = stages["draft_pairs"], stages["publication"]
    for stage, status in ((drafts, "not_implemented"), (publication, "not_reached")):
        assert stage["status"] == status
        assert stage["input_count"] is stage["output_count"] is stage["denominator"] is None
    assert report["trends"] == {
        "status": "unknown", "sample_size": 0, "completed_sample_size": 0,
        "deltas_vs_previous_completed_run": {},
    }

    markdown = render_pipeline_funnel_markdown(report)
    assert "Trend: UNKNOWN (history sample size: 0)" in markdown
    assert "not_implemented" in markdown and "not_reached" in markdown
    assert '"explicit_exclude_count": 0' in markdown
    assert '"legacy_non_promotion_disposition_count": 28' in markdown
    assert '"denominator": null' in markdown
    assert "| POST to COMMENT-DRAFT pairs | not_implemented | UNKNOWN | UNKNOWN | UNKNOWN |" in markdown
    assert "| VK publication | not_reached | UNKNOWN | UNKNOWN | UNKNOWN |" in markdown
    assert fixture["projection_note"].startswith("Aggregate-only safe projection")
