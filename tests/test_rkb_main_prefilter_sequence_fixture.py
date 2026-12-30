import json
from collections import Counter
from pathlib import Path


def test_main_prefilter_sequence_fixture_is_complete():
    fixture_path = (
        Path(__file__).parent
        / "fixtures"
        / "rkb_main_prefilter_sequence_page_35.json"
    )
    fixture = json.loads(fixture_path.read_text(encoding="utf-8"))

    owner_id = fixture["source_identity"]["owner_id"]
    page = fixture["source_page"]
    items = page["items"]
    dispositions = fixture["expected_dispositions"]

    assert page["count"] == 35
    assert len(items) == 35
    assert {item["owner_id"] for item in items} == {owner_id}
    post_ids = [item["id"] for item in items]
    assert len(set(post_ids)) == 35
    assert all(isinstance(item["date"], int) for item in items)
    assert all(isinstance(item["text"], str) and item["text"].strip() for item in items)
    assert all(isinstance(item["attachments"], list) for item in items)
    assert all(isinstance(item["copy_history"], list) for item in items)

    assert len(dispositions) == 35
    sidecar_ids = [row["post_id"] for row in dispositions]
    assert Counter(sidecar_ids) == Counter(post_ids)
    assert all(count == 1 for count in Counter(sidecar_ids).values())
    assert [row["expected_source_position"] for row in dispositions] == list(range(35))
    assert sidecar_ids == post_ids

    required = {
        "deterministic_prefilter_excluded",
        "processed_keep",
        "processed_review",
        "processed_exclude",
        "NOT_PROCESSED",
    }
    assert required <= {row["expected_disposition"] for row in dispositions}
