from __future__ import annotations

import pytest

from scripts.production.rkb_screening import is_positive_evidence_candidate, validate_assessment

AVAILABLE_PASSAGE_IDS = {f"passage-{i}" for i in range(1, 8)}
IDS_ERROR = "RKB assessment cites an unknown or duplicate passage"
SUPPORTED_ERROR = "supported requires direct subject identity and a real passage ID"
PARTIAL_ERROR = "partial requires at least one related returned passage"
NOT_FOUND_ERROR = "not_found requires no supporting IDs and no subject-level relation"


def _assessment(**updates):
    value = {
        "basis": "supported", "relation": "direct_subject",
        "supporting_passage_ids": ["passage-1"], "anchor_strength": "strong",
        "commentability": "high", "reason": "  grounded reason  ",
        "comment_angles": ["  specific angle  "], "unsupported_claims": [],
    }
    value.update(updates)
    return value


CASES = [
    ({}, None),
    ({"basis": "partial", "relation": "contextual_only",
      "supporting_passage_ids": ["passage-2"]}, None),
    ({"basis": "not_found", "relation": "incidental_overlap",
      "supporting_passage_ids": []}, None),
    ({"basis": "not_found", "relation": "unrelated",
      "supporting_passage_ids": []}, None),
    ({"supporting_passage_ids": ["invented"]}, IDS_ERROR),
    ({"supporting_passage_ids": ["passage-1", "passage-1"]}, IDS_ERROR),
    ({"supporting_passage_ids": [""]}, IDS_ERROR),
    ({"supporting_passage_ids": [None]}, IDS_ERROR),
    ({"supporting_passage_ids": [7]}, IDS_ERROR),
    ({"supporting_passage_ids": [f"passage-{i}" for i in range(1, 8)]}, IDS_ERROR),
    ({"relation": "contextual_only"}, SUPPORTED_ERROR),
    ({"supporting_passage_ids": []}, SUPPORTED_ERROR),
    ({"basis": "partial", "relation": "incidental_overlap"}, PARTIAL_ERROR),
    ({"basis": "partial", "supporting_passage_ids": []}, PARTIAL_ERROR),
    ({"basis": "not_found", "relation": "direct_subject"}, NOT_FOUND_ERROR),
    ({"basis": "not_found", "relation": "incidental_overlap",
      "supporting_passage_ids": ["passage-1"]}, NOT_FOUND_ERROR),
    ({"basis": "unsupported"}, "invalid RKB basis assessment"),
    ({"relation": "topic_match"}, "invalid RKB subject relation"),
    ({"anchor_strength": "very_strong"}, "invalid RKB anchor strength"),
    ({"commentability": "extreme"}, "invalid RKB commentability"),
]


@pytest.mark.parametrize(("updates", "expected_error"), CASES)
def test_validate_assessment_uses_only_current_search_passage_ids(updates, expected_error):
    value = _assessment(**updates)
    if expected_error is not None:
        with pytest.raises(ValueError) as error:
            validate_assessment(value, available_passage_ids=AVAILABLE_PASSAGE_IDS)
        assert str(error.value) == expected_error
        return

    assert validate_assessment(value, available_passage_ids=AVAILABLE_PASSAGE_IDS) == {
        "basis": value["basis"], "relation": value["relation"],
        "supporting_passage_ids": value["supporting_passage_ids"],
        "anchor_strength": "strong", "commentability": "high",
        "reason": "grounded reason", "comment_angles": ["specific angle"],
        "unsupported_claims": [],
    }



def _positive_candidate(**rkb_updates):
    rkb = {
        "status": "supported", "basis": "supported", "relation": "direct_subject",
        "anchor_strength": "strong", "commentability": "high",
        "supporting_passage_ids": ["passage-1"],
        "evidence": [{"passage_id": "passage-1", "source_id": "source-1",
                      "locator": "p. 12", "body": "A complete relevant passage."}],
        "retrieval_incomplete": False, "searches": [{"status": "ok", "incomplete": False}],
    }
    rkb.update(rkb_updates)
    return {
        "decision": "keep", "history_relevance": "strong", "historical_anchor": "strong",
        "regional_relevance": "explicit", "commentability": "high",
        "media_unverified": False, "social_fit": "relevant", "rkb_screening": rkb,
    }


def test_positive_candidate_requires_complete_matching_real_evidence():
    assert is_positive_evidence_candidate(_positive_candidate()) is True


def test_positive_candidate_rejects_unavailable_rkb_despite_valid_ur025():
    triage = _positive_candidate(status="unavailable")
    assert is_positive_evidence_candidate(triage) is False


@pytest.mark.parametrize(("field", "value"), [
    ("status", "not_checked"), ("status", "not_applicable"), ("status", "not_searchable"),
    ("status", "partial"), ("status", "not_found_in_checked_queries"), ("status", "unknown"),
    ("basis", "partial"), ("relation", "contextual_only"), ("anchor_strength", "plausible"),
    ("commentability", "medium"), ("supporting_passage_ids", []),
    ("supporting_passage_ids", [""]), ("supporting_passage_ids", ["passage-1", "passage-1"]),
    ("evidence", []),
    ("evidence", [{"passage_id": "other", "source_id": "source-2", "locator": "p. 3", "text": "Other post"}]),
    ("evidence", [{"passage_id": "passage-1", "source_id": "source-1", "text": "No locator"}]),
    ("retrieval_incomplete", True), ("searches", []),
    ("searches", [{"status": "failed", "incomplete": False}]),
    ("searches", [{"status": "ok", "incomplete": True}]),
])
def test_positive_candidate_rejects_incomplete_or_unmatched_rkb(field, value):
    triage = _positive_candidate(**{field: value})
    assert is_positive_evidence_candidate(triage) is False


@pytest.mark.parametrize(("field", "value"), [
    ("decision", "maybe"), ("history_relevance", "weak"), ("historical_anchor", "plausible"),
    ("regional_relevance", "unrelated"), ("commentability", "medium"),
    ("media_unverified", 0), ("social_fit", "intrusive"), ("social_fit", None),
])
def test_positive_candidate_preserves_ur025_gate(field, value):
    triage = _positive_candidate()
    triage[field] = value
    assert is_positive_evidence_candidate(triage) is False
