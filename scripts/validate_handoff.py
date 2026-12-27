"""Validate the required structure of an AI handoff Markdown file."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = (
    "Background",
    "Objective",
    "Known Facts",
    "Completed",
    "Not Completed",
    "Risks and Unknowns",
    "Next Steps",
    "Acceptance Criteria",
)


def validate_handoff(path: Path) -> list[str]:
    """Return validation errors; an empty list means structural success."""
    if not path.is_file():
        return [f"File not found: {path}"]

    content = path.read_text(encoding="utf-8")
    headings = list(re.finditer(r"^## (.+?)\s*$", content, re.MULTILINE))
    section_bodies: dict[str, str] = {}

    for index, heading in enumerate(headings):
        name = heading.group(1).strip()
        body_start = heading.end()
        body_end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
        section_bodies[name] = content[body_start:body_end].strip()

    errors: list[str] = []
    for section in REQUIRED_SECTIONS:
        if section not in section_bodies:
            errors.append(f"Missing required section: {section}")
        elif not section_bodies[section]:
            errors.append(f"Empty required section: {section}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="Markdown handoff file to validate")
    args = parser.parse_args()

    errors = validate_handoff(args.path)
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1

    print(f"PASS: {args.path} contains all required non-empty sections.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
