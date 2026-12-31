import json
import unittest
from pathlib import Path
from scripts.prepare_classification_blind_suite import build_blind_suite

ROOT = Path(__file__).resolve().parents[1]

class ClassificationBlindSuiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cq = json.loads((ROOT / "tests/fixtures/content_quality_cases_v1.json").read_text(encoding="utf-8"))
        cls.semantic = json.loads((ROOT / "tests/fixtures/classification_semantic_cases_v1.json").read_text(encoding="utf-8"))
        cls.blind, cls.mapping = build_blind_suite(cls.cq, cls.semantic)

    def test_combines_all_25_cases(self):
        self.assertEqual(self.blind["case_count"], 25)
        self.assertEqual(len(self.blind["cases"]), 25)

    def test_case_ids_are_opaque_and_unique(self):
        ids = [case["case_id"] for case in self.blind["cases"]]
        self.assertEqual(ids, [f"BLIND-{i:03d}" for i in range(1, 26)])
        self.assertEqual(len(ids), len(set(ids)))

    def test_no_test_family_or_focus_leaks(self):
        forbidden = {"family", "focus", "origin_suite", "origin_case_id", "origin_family", "origin_focus", "answer_key", "expected", "gold"}
        for case in self.blind["cases"]:
            self.assertTrue(forbidden.isdisjoint(case))
            for source in case["source_records"]:
                self.assertTrue(forbidden.isdisjoint(source))
                self.assertRegex(source["source_id"], r"^BLIND-\d{3}-SRC-\d{2}$")

    def test_mapping_is_separate_from_model_input(self):
        self.assertEqual(len(self.mapping), 25)
        mapping_text = json.dumps(self.mapping)
        blind_text = json.dumps(self.blind)
        self.assertNotIn("origin_case_id", blind_text)
        self.assertNotIn("origin_focus", blind_text)
        self.assertIn("origin_case_id", mapping_text)

    def test_blind_fixture_matches_reproducible_build(self):
        checked_in = json.loads((ROOT / "tests/fixtures/classification_blind_inputs_v1.json").read_text(encoding="utf-8"))
        self.assertEqual(checked_in, self.blind)

    def test_source_records_are_preserved_without_original_ids(self):
        for case in self.blind["cases"]:
            for source in case["source_records"]:
                self.assertIn("source_kind", source)
                self.assertIn("content", source)
                self.assertNotRegex(source["source_id"], r"^(CS-|SRC-)")

if __name__ == "__main__":
    unittest.main()
