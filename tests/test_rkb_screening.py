import asyncio
import threading
import unittest
from types import SimpleNamespace

from prototype.rkb_screening import (
    AsyncSearchBridge,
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
        self.assertEqual(summary["status"], "not_found_in_checked_queries")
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


class AsyncSearchBridgeTests(unittest.TestCase):
    def test_runs_multiple_searches_on_one_persistent_loop_thread(self):
        bridge = AsyncSearchBridge()
        try:
            async def identify():
                return id(asyncio.get_running_loop()), threading.get_ident()

            first = bridge.run(identify())
            second = bridge.run(identify())
            self.assertEqual(first, second)
            self.assertNotEqual(first[1], threading.get_ident())
        finally:
            bridge.close()

    def test_rejects_non_awaitables(self):
        bridge = AsyncSearchBridge()
        try:
            with self.assertRaises(TypeError):
                bridge.run("not an awaitable")
        finally:
            bridge.close()

    def test_rejects_reentrant_calls_from_the_search_loop(self):
        bridge = AsyncSearchBridge()
        try:
            async def reenter():
                async def nested():
                    return None

                with self.assertRaises(RuntimeError):
                    bridge.run(nested())
                return "rejected"

            self.assertEqual(bridge.run(reenter()), "rejected")
        finally:
            bridge.close()

    def test_timeout_cancels_the_search_and_fails_the_bridge_closed(self):
        bridge = AsyncSearchBridge()
        cancelled = threading.Event()
        try:
            async def slow_search():
                try:
                    await asyncio.sleep(10)
                except asyncio.CancelledError:
                    cancelled.set()
                    raise

            with self.assertRaises(TimeoutError):
                bridge.run(slow_search(), timeout_seconds=0.05)
            self.assertTrue(cancelled.wait(1.0))
            self.assertTrue(bridge.failed)

            async def another_search():
                return None

            with self.assertRaises(RuntimeError):
                bridge.run(another_search())
        finally:
            bridge.close()

    def test_closed_bridge_rejects_new_searches(self):
        bridge = AsyncSearchBridge()
        bridge.close()

        async def search():
            return None

        with self.assertRaises(RuntimeError):
            bridge.run(search())


if __name__ == "__main__":
    unittest.main()
