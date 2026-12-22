import unittest

from prototype.comment_quality import assess_comment_style


class CommentStyleTests(unittest.TestCase):
    def test_natural_fact_first_comment_is_accepted(self):
        result = assess_comment_style(
            "В описи 1901 года этот корпус уже указан как каменный; значит, перестройка произошла раньше, чем можно предположить по поздней фотографии."
        )
        self.assertTrue(result["accepted"])
        self.assertEqual(result["reasons"], [])

    def test_neural_cliche_is_rejected(self):
        result = assess_comment_style(
            "Стоит отметить, что это действительно интересная страница истории города."
        )
        self.assertFalse(result["accepted"])
        self.assertIn("neural_cliche", result["reasons"])

    def test_generic_praise_without_information_is_rejected(self):
        result = assess_comment_style("Очень интересно!")
        self.assertFalse(result["accepted"])
        self.assertIn("generic_praise_only", result["reasons"])

    def test_repeated_opening_is_rejected(self):
        first = "В этой архивной описи 1901 года указана прежняя планировка здания."
        second = "В этой архивной описи 1910 года отмечена новая пристройка."
        result = assess_comment_style(second, [first])
        self.assertFalse(result["accepted"])
        self.assertIn("repeated_opening", result["reasons"])

    def test_near_duplicate_is_rejected_even_with_small_edits(self):
        first = "В описи 1901 года указано, что здание уже использовалось как школа, а рядом находился сад."
        second = "В описи 1902 года указано, что здание уже использовалось как школа, а рядом находился сад."
        result = assess_comment_style(second, [first])
        self.assertFalse(result["accepted"])
        self.assertIn("near_duplicate_comment", result["reasons"])

    def test_distinct_approach_is_not_blocked_by_previous_comment(self):
        first = "В описи 1901 года здание названо школой; это помогает уточнить раннюю хронологию."
        second = "Здесь важнее не дата постройки, а функция участка: на плане он показан как сад."
        result = assess_comment_style(second, [first])
        self.assertTrue(result["accepted"])


if __name__ == "__main__":
    unittest.main()
