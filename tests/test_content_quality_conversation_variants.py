import json
import unittest
from pathlib import Path


FIXTURE_PATH = (
    Path(__file__).parent
    / "fixtures"
    / "content_quality_conversation_variants_v1.json"
)


class ContentQualityConversationVariantTests(unittest.TestCase):
    def setUp(self) -> None:
        self.fixture = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))

    def test_fixture_keeps_answer_key_sealed(self) -> None:
        self.assertIs(self.fixture["answer_key_included"], False)

    def test_variant_ids_are_unique_and_non_empty(self) -> None:
        variant_ids = [
            case["case_variant_id"] for case in self.fixture["cases"]
        ]
        self.assertTrue(variant_ids)
        self.assertEqual(len(variant_ids), len(set(variant_ids)))
        self.assertTrue(all(variant_ids))

    def test_variants_keep_parent_case_reference(self) -> None:
        for case in self.fixture["cases"]:
            with self.subTest(case_variant_id=case.get("case_variant_id")):
                self.assertTrue(case.get("parent_case_id"))
                self.assertTrue(case.get("handoff_excerpt", "").strip())

    def test_source_ids_are_unique_within_each_variant(self) -> None:
        for case in self.fixture["cases"]:
            with self.subTest(case_variant_id=case.get("case_variant_id")):
                sources = case.get("source_records")
                self.assertIsInstance(sources, list)
                source_ids = [source["source_id"] for source in sources]
                self.assertEqual(len(source_ids), len(set(source_ids)))


if __name__ == "__main__":
    unittest.main()
