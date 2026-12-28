import hashlib
import json
import unittest
from types import SimpleNamespace
from uuid import uuid4

from prototype.rkb_screening import (
    collect_rkb_tool_evidence,
    normalize_search_result,
    summarize_search_results,
    validate_assessment,
    validate_query_plan,
)


def hit(passage_id="p1", text="В Роминтенской пуще Вильгельм II охотился в 1890 году."):
    return SimpleNamespace(
        id=passage_id,
        kind="source",
        text=text,
        metadata=SimpleNamespace(
            title="60 краеведческих маршрутов",
            locator="стр. 105",
            citation="Миловский, 2010",
            source_provenance=None,
        ),
        dependencies=SimpleNamespace(source_ids=("source-1",)),
    )


class RKBQueryPlanTests(unittest.TestCase):
    def test_accepts_one_or_two_bounded_queries(self):
        self.assertEqual(
            validate_query_plan(["Роминтенская пуща Вильгельм II охота 1890"], decision="keep"),
            ["Роминтенская пуща Вильгельм II охота 1890"],
        )

    def test_rejects_more_than_two_and_oversized_queries(self):
        with self.assertRaises(ValueError):
            validate_query_plan(["query phrase one", "query phrase two", "query phrase three"], decision="keep")
        with self.assertRaises(ValueError):
            validate_query_plan(["x" * 241], decision="keep")

    def test_excluded_post_cannot_schedule_search(self):
        with self.assertRaises(ValueError):
            validate_query_plan(["historical query phrase"], decision="exclude")

    def test_empty_plan_is_valid_for_unsearchable_maybe(self):
        self.assertEqual(validate_query_plan([], decision="maybe"), [])


class RKBSearchOutcomeTests(unittest.TestCase):
    def test_normalizes_source_bound_query_result(self):
        result = SimpleNamespace(status="ok", mode="hybrid", reason=None, evidence=(hit(text="x" * 3000),))
        value = normalize_search_result(result, query="история объекта в регионе")
        self.assertEqual(value["status"], "ok")
        self.assertEqual(len(value["evidence"]), 1)
        self.assertEqual(len(value["evidence"][0]["text"]), 1200)
        self.assertEqual(value["evidence"][0]["source_id"], "source-1")
        self.assertEqual(value["evidence"][0]["locator"], "стр. 105")
        self.assertTrue(value["incomplete"])
        self.assertEqual(value["limitation"], "bounded_hybrid_top_k")

    def test_adapts_actual_rkb_fused_search_result(self):
        fused_hit = SimpleNamespace(
            passage_id="passage-9",
            source_id="source-9",
            revision=3,
            locator="стр. 105",
            body="В Роминтенской пуще...",
            bibliography="Миловский, 2010",
            source_provenance={"title": "60 краеведческих маршрутов"},
        )
        result = SimpleNamespace(
            evidence=(fused_hit,),
            incomplete=True,
            limitation="bounded_ann_recall_unverified",
        )
        value = normalize_search_result(result, query="Роминтенская пуща Вильгельм II")
        self.assertEqual(value["status"], "ok")
        self.assertEqual(value["mode"], "hybrid")
        self.assertEqual(value["evidence"][0]["passage_id"], "passage-9")
        self.assertEqual(value["evidence"][0]["title"], "60 краеведческих маршрутов")
        self.assertTrue(value["incomplete"])
        self.assertEqual(value["limitation"], "bounded_ann_recall_unverified")

    def test_empty_bounded_fused_result_keeps_retrieval_limitation(self):
        result = SimpleNamespace(evidence=(), incomplete=True, limitation="bounded_ann_recall_unverified")
        value = normalize_search_result(result, query="узкая тема")
        summary = summarize_search_results([value])
        self.assertEqual(summary["status"], "unavailable")
        self.assertEqual(summary["reason"], "bounded_search_no_evidence")
        self.assertTrue(summary["retrieval_incomplete"])
        self.assertIn("bounded_ann_recall_unverified", summary["limitations"])

    def test_unavailable_is_not_zero_results(self):
        result = SimpleNamespace(status="unavailable", mode=None, reason="not_ready", evidence=())
        value = normalize_search_result(result, query="история объекта в регионе")
        self.assertEqual(summarize_search_results([value])["status"], "unavailable")

    def test_only_all_successful_empty_queries_become_not_found_in_checked_queries(self):
        empty = {"status": "ok", "query": "точный запрос по истории", "reason": "", "evidence": []}
        failed = {"status": "unavailable", "query": "альтернативная форма", "reason": "not_ready", "evidence": []}
        self.assertEqual(summarize_search_results([empty])["status"], "not_found_in_checked_queries")
        self.assertEqual(summarize_search_results([empty, failed])["status"], "unavailable")

    def test_partial_coverage_preserves_actual_hit(self):
        found = normalize_search_result(
            SimpleNamespace(status="ok", mode="hybrid", evidence=(hit(),)),
            query="Роминтенская пуща Вильгельм II",
        )
        failed = {"status": "unavailable", "query": "alternate", "reason": "deadline_exceeded", "evidence": []}
        summary = summarize_search_results([found, failed])
        self.assertEqual(summary["evidence"][0]["passage_id"], "p1")

    def test_model_cannot_cite_unknown_passage_id(self):
        value = {
            "basis": "supported", "relation": "direct_subject",
            "supporting_passage_ids": ["invented"],
            "anchor_strength": "strong", "commentability": "high", "reason": "Подтверждается.",
        }
        with self.assertRaises(ValueError):
            validate_assessment(value, available_passage_ids={"p1"})

    def test_supported_requires_direct_identity_and_real_passage(self):
        direct = {
            "basis": "supported", "relation": "direct_subject",
            "supporting_passage_ids": ["p1"],
            "anchor_strength": "strong", "commentability": "high", "reason": "Тот же объект подтверждён.",
        }
        self.assertEqual(
            validate_assessment(direct, available_passage_ids={"p1"})["relation"],
            "direct_subject",
        )
        contextual = {**direct, "relation": "contextual_only"}
        with self.assertRaises(ValueError):
            validate_assessment(contextual, available_passage_ids={"p1"})
        no_id = {**direct, "supporting_passage_ids": []}
        with self.assertRaises(ValueError):
            validate_assessment(no_id, available_passage_ids={"p1"})

    def test_partial_requires_a_real_related_passage(self):
        contextual = {
            "basis": "partial", "relation": "contextual_only",
            "supporting_passage_ids": ["p1"],
            "anchor_strength": "plausible", "commentability": "medium", "reason": "Другой объект в том же районе.",
        }
        self.assertEqual(validate_assessment(contextual, available_passage_ids={"p1"})["basis"], "partial")
        with self.assertRaises(ValueError):
            validate_assessment({**contextual, "supporting_passage_ids": []}, available_passage_ids={"p1"})
        with self.assertRaises(ValueError):
            validate_assessment({**contextual, "relation": "unrelated"}, available_passage_ids={"p1"})

    def test_not_found_requires_no_subject_related_passages(self):
        value = {
            "basis": "not_found", "relation": "incidental_overlap",
            "supporting_passage_ids": [],
            "anchor_strength": "none", "commentability": "low", "reason": "Совпали слова, не сюжет.",
        }
        self.assertEqual(validate_assessment(value, available_passage_ids={"p1"})["relation"], "incidental_overlap")
        with self.assertRaises(ValueError):
            validate_assessment({**value, "relation": "contextual_only"}, available_passage_ids={"p1"})




class OpenCodeToolEvidenceTests(unittest.TestCase):
    def _snapshot(self):
        return {
            "dataset_slug": "zigomaro/rkb-pg-checkpoints",
            "dataset_version": 42,
            "manifest_sha256": "a" * 64,
            "database_generation": "rkb-v4-test-generation",
            "base_sequence": 100,
            "snapshot_time": "2026-12-27T12:00:00Z",
            "coverage": {"source_heads": 12, "min_sequence": 1, "max_sequence": 100},
            "applied_sequence": 100,
            "postgres_version": "170011",
            "pgvector_version": "0.8.4",
        }

    def _event(self, query, *, result_status="evidence_returned", evidence=None,
               tool_status="completed", result_session="session-1", tool_id="tool-1",
               snapshot=None):
        invocation_id = str(uuid4())
        result = {
            "codec": "rkb.local-search-result.v1",
            "status": result_status,
            "invocation_id": invocation_id,
            "opencode_session_id": result_session,
            "opencode_message_id": "message-1",
            "opencode_tool_call_id": tool_id,
            "query_sha256": hashlib.sha256(query.encode("utf-8")).hexdigest(),
            "result_incomplete": False,
            "limitation": "bounded_ann_recall_unverified",
            "evidence": evidence if evidence is not None else [{
                "passage_id": "passage-1",
                "source_id": "source-1",
                "revision": 1,
                "locator": "стр. 12",
                "title": "История края",
                "body": "В 1890 году на этом месте...",
                "bibliography": "Автор, 1890",
            }] if result_status == "evidence_returned" else [],
        }
        if snapshot is not None:
            result["snapshot"] = snapshot
        part = {
            "sessionID": "session-1",
            "messageID": "message-1",
            "type": "tool",
            "id": tool_id,
            "tool": "rkb_search",
            "state": {
                "status": tool_status,
                "input": {"query": query},
            },
        }
        if tool_status == "completed":
            part["state"]["output"] = json.dumps(result, ensure_ascii=False)
        return json.dumps({"type": "tool_use", "part": part}, ensure_ascii=False)

    def test_completed_same_run_tool_results_supply_exact_passage_ids(self):
        first = "история конкретного объекта в Кёнигсберге"
        second = "прежнее назначение здания и дата"
        e1 = self._event(first, tool_id="tool-1", snapshot=self._snapshot())
        e2 = self._event(second, tool_id="tool-2", evidence=[{
            "passage_id": "passage-2", "source_id": "source-2", "body": "Исторический факт."
        }])
        result = collect_rkb_tool_evidence(e1 + "\n" + e2, [first, second])
        self.assertEqual(result["status"], "ready")
        self.assertEqual(result["available_passage_ids"], ["passage-1", "passage-2"])
        self.assertEqual(len(result["tool_invocations"]), 2)
        self.assertEqual(result["snapshot"]["dataset_version"], 42)

    def test_same_run_evidence_does_not_require_snapshot_metadata(self):
        query = "запрос к актуальной базе без backup metadata"
        result = collect_rkb_tool_evidence(self._event(query), [query])
        self.assertEqual(result["status"], "ready")
        self.assertEqual(result["available_passage_ids"], ["passage-1"])
        self.assertIsNone(result["snapshot"])

    def test_snapshot_metadata_is_observational_not_a_consistency_gate(self):
        first = "история конкретного объекта в Кёнигсберге"
        second = "прежнее назначение здания и дата"
        e1 = self._event(first, tool_id="tool-1", snapshot={"dataset_version": 7})
        e2 = self._event(second, tool_id="tool-2", snapshot={
            "dataset_version": 99, "manifest_sha256": "different"
        }, evidence=[{
            "passage_id": "passage-2", "source_id": "source-2", "body": "Другой фрагмент."
        }])
        result = collect_rkb_tool_evidence(e1 + "\n" + e2, [first, second])
        self.assertEqual(result["status"], "ready", result)
        self.assertEqual(result["available_passage_ids"], ["passage-1", "passage-2"])
        self.assertEqual(result["snapshot"], {"dataset_version": 7})

    def test_empty_snapshot_missing_call_and_tool_error_never_become_not_found(self):
        query = "точный исторический запрос для объекта"
        empty = self._event(query, result_status="no_passages_in_snapshot")
        result = collect_rkb_tool_evidence(empty, [query])
        self.assertEqual(result["status"], "unavailable")
        self.assertEqual(result["reason"], "no_passages_in_snapshot")
        self.assertIsNone(result.get("basis"))

        missing = collect_rkb_tool_evidence('{"type":"text","text":"{}"}', [query])
        self.assertEqual(missing["status"], "unavailable")
        self.assertEqual(missing["reason"], "rkb_tool_not_called")

        failed = collect_rkb_tool_evidence(self._event(query, tool_status="error"), [query])
        self.assertEqual(failed["status"], "unavailable")
        self.assertEqual(failed["reason"], "search_incomplete")

    def test_tool_result_must_match_call_message_and_session_ids(self):
        query = "точный исторический запрос для объекта"
        result = collect_rkb_tool_evidence(
            self._event(query, result_session="different-session"), [query]
        )
        self.assertEqual(result["status"], "unavailable")
        self.assertEqual(result["reason"], "rkb_tool_result_identity_mismatch")

        wrong_message = self._event(query)
        value = json.loads(wrong_message)
        tool_result = json.loads(value["part"]["state"]["output"])
        tool_result["opencode_message_id"] = "different-message"
        value["part"]["state"]["output"] = json.dumps(tool_result)
        result = collect_rkb_tool_evidence(json.dumps(value), [query])
        self.assertEqual(result["status"], "unavailable")
        self.assertEqual(result["reason"], "rkb_tool_result_identity_mismatch")

        wrong_tool_call = self._event(query)
        value = json.loads(wrong_tool_call)
        tool_result = json.loads(value["part"]["state"]["output"])
        tool_result["opencode_tool_call_id"] = "different-tool-call"
        value["part"]["state"]["output"] = json.dumps(tool_result)
        result = collect_rkb_tool_evidence(json.dumps(value), [query])
        self.assertEqual(result["status"], "unavailable")
        self.assertEqual(result["reason"], "rkb_tool_result_identity_mismatch")

        wrong_query = self._event("другой незапланированный запрос")
        result = collect_rkb_tool_evidence(wrong_query, [query])
        self.assertEqual(result["status"], "unavailable")
        self.assertEqual(result["reason"], "rkb_tool_query_mismatch")


if __name__ == "__main__":
    unittest.main()
