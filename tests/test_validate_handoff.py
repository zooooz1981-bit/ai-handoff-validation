import tempfile
import unittest
from pathlib import Path

from scripts.validate_handoff import REQUIRED_SECTIONS, validate_handoff


def make_document(sections: dict[str, str] | None = None) -> str:
    values = sections or {name: "Recorded test content." for name in REQUIRED_SECTIONS}
    return "# AI Handoff Record\n\n" + "\n\n".join(
        f"## {name}\n\n{values[name]}" for name in values
    ) + "\n"


class ValidateHandoffTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.path = Path(self.temp_dir.name) / "handoff.md"

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_valid_document_passes(self) -> None:
        self.path.write_text(make_document(), encoding="utf-8")
        self.assertEqual(validate_handoff(self.path), [])

    def test_missing_section_fails(self) -> None:
        sections = {name: "Recorded test content." for name in REQUIRED_SECTIONS}
        sections.pop("Known Facts")
        self.path.write_text(make_document(sections), encoding="utf-8")
        self.assertIn(
            "Missing required section: Known Facts",
            validate_handoff(self.path),
        )

    def test_empty_section_fails(self) -> None:
        sections = {name: "Recorded test content." for name in REQUIRED_SECTIONS}
        sections["Next Steps"] = ""
        self.path.write_text(make_document(sections), encoding="utf-8")
        self.assertIn(
            "Empty required section: Next Steps",
            validate_handoff(self.path),
        )

    def test_missing_file_fails(self) -> None:
        errors = validate_handoff(self.path)
        self.assertEqual(len(errors), 1)
        self.assertTrue(errors[0].startswith("File not found:"))


if __name__ == "__main__":
    unittest.main()
