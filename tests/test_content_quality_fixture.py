import json
import unittest
from pathlib import Path


FIXTURE_PATH = (
    Path(__file__).parent
    / "fixtures"
    / "content_quality_cases_v1.json"
)


class ContentQualityFixtureTests(unittest.TestCase):
    def setUp(self) -> None:
        self.fixture = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))

    def test_fixture_declares_no_answer_key(self) -> None:
        self.assertIs(self.fixture["answer_key_included"], False)

    def test_case_ids_are_unique_and_non_empty(self) -> None:
        case_ids = [case["case_id"] for case in self.fixture["cases"]]
        self.assertTrue(case_ids)
        self.assertEqual(len(case_ids), len(set(case_ids)))
        self.assertTrue(all(case_ids))

    def test_every_case_has_handoff_excerpt_and_source_records(self) -> None:
        for case in self.fixture["cases"]:
            with self.subTest(case_id=case.get("case_id")):
                self.assertIsInstance(case.get("handoff_excerpt"), str)
                self.assertTrue(case["handoff_excerpt"].strip())
                self.assertIsInstance(case.get("source_records"), list)

    def test_source_records_have_unique_ids_per_case(self) -> None:
        for case in self.fixture["cases"]:
            with self.subTest(case_id=case.get("case_id")):
                source_ids = [
                    source["source_id"] for source in case["source_records"]
                ]
                self.assertEqual(len(source_ids), len(set(source_ids)))


if __name__ == "__main__":
    unittest.main()
