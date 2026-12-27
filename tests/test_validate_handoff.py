import tempfile
import unittest
from pathlib import Path

from scripts.validate_handoff import REQUIRED_SECTIONS, validate_handoff


def make_document(sections: dict[str, str] | None = None) -> str:
    values = sections if sections is not None else {
        name: "Recorded test content." for name in REQUIRED_SECTIONS
    }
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

    def test_whitespace_only_section_fails(self) -> None:
        sections = {name: "Recorded test content." for name in REQUIRED_SECTIONS}
        sections["Next Steps"] = "   \n   "
        self.path.write_text(make_document(sections), encoding="utf-8")
        self.assertIn(
            "Empty required section: Next Steps",
            validate_handoff(self.path),
        )

    def test_missing_file_fails(self) -> None:
        errors = validate_handoff(self.path)
        self.assertEqual(len(errors), 1)
        self.assertTrue(errors[0].startswith("File not found:"))

    def test_heading_inside_fenced_code_is_ignored(self) -> None:
        sections = {name: "Recorded test content." for name in REQUIRED_SECTIONS}
        sections.pop("Known Facts")
        document = make_document(sections)
        fence = chr(96) * 3
        document += f"\n\n{fence}markdown\n## Known Facts\nFake heading inside code.\n{fence}\n"
        self.path.write_text(document, encoding="utf-8")
        self.assertIn(
            "Missing required section: Known Facts",
            validate_handoff(self.path),
        )

    def test_duplicate_required_section_fails(self) -> None:
        document = make_document()
        document += "\n\n## Objective\n\nDuplicate objective content.\n"
        self.path.write_text(document, encoding="utf-8")
        self.assertIn(
            "Duplicate required section: Objective",
            validate_handoff(self.path),
        )

    def test_mixed_fence_delimiter_does_not_close_code_block(self) -> None:
        sections = {name: "Recorded test content." for name in REQUIRED_SECTIONS}
        sections.pop("Known Facts")
        document = make_document(sections)
        fence = chr(96) * 3
        mixed_closer = chr(96) * 2 + "~"
        document += (
            f"\\n\\n{fence}markdown\\n"
            f"{mixed_closer}\\n"
            "## Known Facts\\nFake heading after invalid mixed fence.\\n"
        )
        self.path.write_text(document, encoding="utf-8")
        self.assertIn(
            "Missing required section: Known Facts",
            validate_handoff(self.path),
        )


if __name__ == "__main__":
    unittest.main()
