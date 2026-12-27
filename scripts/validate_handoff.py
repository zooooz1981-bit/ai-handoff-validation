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


def _remove_fenced_code_blocks(content: str) -> str:
    """Remove fenced Markdown code blocks before interpreting headings."""
    kept_lines: list[str] = []
    fence_char: str | None = None
    fence_length = 0
    fence_pattern = re.compile("^ {0,3}(" + chr(96) + "{3,}|~{3,})")
    closing_pattern = re.compile("^ {0,3}(" + chr(96) + "{3,}|~{3,})[ \t]*$")

    for line in content.splitlines():
        if fence_char is None:
            opening = fence_pattern.match(line)
            if opening:
                fence = opening.group(1)
                fence_char = fence[0]
                fence_length = len(fence)
                continue
            kept_lines.append(line)
            continue

        # A closing fence must use only the same delimiter character and
        # contain at least as many characters as the opening fence.
        closing = closing_pattern.match(line)
        if (
            closing
            and closing.group(1)[0] == fence_char
            and len(closing.group(1)) >= fence_length
        ):
            fence_char = None
            fence_length = 0

    return "\n".join(kept_lines)


def validate_handoff(path: Path) -> list[str]:
    """Return structural errors; an empty list means structural success."""
    if not path.is_file():
        return [f"File not found: {path}"]

    content = _remove_fenced_code_blocks(path.read_text(encoding="utf-8"))
    headings = list(re.finditer(r"^## (.+?)\s*$", content, re.MULTILINE))
    section_bodies: dict[str, list[str]] = {}

    for index, heading in enumerate(headings):
        name = heading.group(1).strip()
        body_start = heading.end()
        body_end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
        section_bodies.setdefault(name, []).append(content[body_start:body_end].strip())

    errors: list[str] = []
    for section in REQUIRED_SECTIONS:
        bodies = section_bodies.get(section)
        if not bodies:
            errors.append(f"Missing required section: {section}")
        elif len(bodies) > 1:
            errors.append(f"Duplicate required section: {section}")
        elif not bodies[0]:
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
