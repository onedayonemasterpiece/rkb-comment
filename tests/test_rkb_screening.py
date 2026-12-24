import unittest
from types import SimpleNamespace
from prototype.rkb_screening import normalize_search_result, summarize_search_results, validate_assessment, validate_query_plan


def hit(passage_id="p1", text="В Роминтенской пуще Вильгельм II охотился в 1890 году."):
    return SimpleNamespace(id=passage_id, kind="source", text=text,
        metadata=SimpleNamespace(title="60 краеведческих маршрутов", locator="стр. 105", citation="Миловский, 2010"),
        dependencies=SimpleNamespace(source_ids=("source-1",)))


class RKBQueryPlanTests(unittest.TestCase):
    def test_accepts_one_or_two_bounded_queries(self):
        self.assertEqual(validate_query_plan(["Роминтенская пуща Вильгельм II охота 1890"], decision="keep"),
                         ["Роминтенская пуща Вильгельм II охота 1890"])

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
    def test_normalizes_source_bound_hybrid_evidence_and_bounds_excerpt(self):
        result = SimpleNamespace(status="ok", mode="hybrid", reason=None, evidence=(hit(text="x" * 3000),))
        value = normalize_search_result(result, query="история объекта в регионе")
        self.assertEqual(value["status"], "ok")
        self.assertEqual(len(value["evidence"]), 1)
        self.assertEqual(len(value["evidence"][0]["text"]), 1200)
        self.assertEqual(value["evidence"][0]["source_id"], "source-1")
        self.assertEqual(value["evidence"][0]["locator"], "стр. 105")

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
        found = normalize_search_result(SimpleNamespace(status="ok", mode="hybrid", evidence=(hit(),)),
                                        query="Роминтенская пуща Вильгельм II")
        failed = {"status": "unavailable", "query": "alternate", "reason": "deadline_exceeded", "evidence": []}
        self.assertEqual(summarize_search_results([found, failed])["evidence"][0]["passage_id"], "p1")

    def test_model_cannot_cite_unknown_passage_id(self):
        value = {"basis": "supported", "supporting_passage_ids": ["invented"],
                 "anchor_strength": "strong", "commentability": "high", "reason": "Подтверждается."}
        with self.assertRaises(ValueError):
            validate_assessment(value, available_passage_ids={"p1"})

    def test_supported_requires_a_real_passage_id(self):
        value = {"basis": "supported", "supporting_passage_ids": [],
                 "anchor_strength": "strong", "commentability": "high", "reason": "Подтверждается."}
        with self.assertRaises(ValueError):
            validate_assessment(value, available_passage_ids={"p1"})

    def test_valid_supported_assessment(self):
        value = {"basis": "supported", "supporting_passage_ids": ["p1"],
                 "anchor_strength": "strong", "commentability": "high", "reason": "Опора есть."}
        self.assertEqual(validate_assessment(value, available_passage_ids={"p1"})["basis"], "supported")


if __name__ == "__main__":
    unittest.main()
