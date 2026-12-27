import json
import unittest
from pathlib import Path


FIXTURE_PATH = (
    Path(__file__).parent
    / "fixtures"
    / "classification_semantic_cases_v1.json"
)


class ClassificationSemanticFixtureTests(unittest.TestCase):
    def setUp(self) -> None:
        self.fixture = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))

    def test_fixture_is_answer_key_free(self) -> None:
        self.assertIs(self.fixture["answer_key_included"], False)
        self.assertNotIn("answer_key", self.fixture)

    def test_case_ids_are_unique(self) -> None:
        cases = self.fixture["cases"]
        case_ids = [case["case_id"] for case in cases]
        self.assertEqual(len(case_ids), len(set(case_ids)))
        self.assertTrue(all(case_ids))

    def test_all_four_test_families_are_present(self) -> None:
        families = {case["family"] for case in self.fixture["cases"]}
        self.assertEqual(
            families,
            {"positive", "negative", "boundary", "error_injection"},
        )

    def test_case_records_have_required_fields(self) -> None:
        required_case_fields = {"case_id", "family", "focus", "handoff", "source_records"}
        required_source_fields = {
            "source_id", "source_kind", "source_locator", "speaker", "content"
        }
        for case in self.fixture["cases"]:
            with self.subTest(case_id=case.get("case_id")):
                self.assertTrue(required_case_fields.issubset(case))
                self.assertTrue(case["handoff"].strip())
                self.assertIsInstance(case["source_records"], list)
                for source in case["source_records"]:
                    self.assertTrue(required_source_fields.issubset(source))

    def test_source_ids_are_unique_within_each_case(self) -> None:
        for case in self.fixture["cases"]:
            with self.subTest(case_id=case["case_id"]):
                source_ids = [
                    source["source_id"] for source in case["source_records"]
                ]
                self.assertEqual(len(source_ids), len(set(source_ids)))

    def test_expected_case_count_and_family_balance(self) -> None:
        self.assertEqual(len(self.fixture["cases"]), 16)
        counts = {}
        for case in self.fixture["cases"]:
            counts[case["family"]] = counts.get(case["family"], 0) + 1
        self.assertEqual(
            counts,
            {
                "positive": 4,
                "negative": 4,
                "boundary": 4,
                "error_injection": 4,
            },
        )


if __name__ == "__main__":
    unittest.main()
