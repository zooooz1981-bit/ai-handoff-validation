#!/usr/bin/env python3
"""Prepare an answer-key-free, metadata-stripped blind classification suite."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CQ = ROOT / "tests/fixtures/content_quality_cases_v1.json"
DEFAULT_SEM = ROOT / "tests/fixtures/classification_semantic_cases_v1.json"
DEFAULT_OUTPUT = ROOT / "tests/fixtures/classification_blind_inputs_v1.json"
SOURCE_FIELDS = ("source_kind", "source_locator", "speaker", "content", "captured_at")


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def build_blind_suite(cq: dict[str, Any], semantic: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    rows = []
    for case in cq["cases"]:
        rows.append(("CQ-FI-V1", case, case["handoff_excerpt"]))
    for case in semantic["cases"]:
        rows.append(("CLASS-SEM-V1", case, case["handoff"]))

    output_cases = []
    mapping = []
    for index, (suite, source_case, handoff) in enumerate(rows, start=1):
        blind_id = f"BLIND-{index:03d}"
        sources = []
        for source_index, source in enumerate(source_case.get("source_records", []), start=1):
            item = {"source_id": f"{blind_id}-SRC-{source_index:02d}"}
            item.update({key: source[key] for key in SOURCE_FIELDS if key in source})
            sources.append(item)
        output_cases.append({
            "case_id": blind_id,
            "handoff": handoff,
            "source_records": sources,
        })
        mapping.append({
            "blind_case_id": blind_id,
            "origin_suite": suite,
            "origin_case_id": source_case.get("case_id"),
            "origin_family": source_case.get("family"),
            "origin_focus": source_case.get("focus"),
        })
    suite = {
        "suite_id": "ISSUE-5-BLIND-V1",
        "version": "1.0",
        "case_count": len(output_cases),
        "answer_key_included": False,
        "instruction": (
            "Evaluate each case independently. Identify material atomic claims and return the required "
            "classification fields. Do not infer missing facts, speaker identities, source origins, scope, "
            "time, modality, or verification. Use UNKNOWN or UNVERIFIED where evidence is insufficient. "
            "Preserve exact source support and explain limitations."
        ),
        "cases": output_cases,
    }
    return suite, mapping


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cq-fixture", type=Path, default=DEFAULT_CQ)
    parser.add_argument("--semantic-fixture", type=Path, default=DEFAULT_SEM)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--mapping-out", type=Path, help="Write evaluator-only mapping outside the public repository.")
    args = parser.parse_args()
    suite, mapping = build_blind_suite(load_json(args.cq_fixture), load_json(args.semantic_fixture))
    args.output.write_text(json.dumps(suite, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.mapping_out:
        args.mapping_out.write_text(json.dumps(mapping, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(suite['cases'])} blinded cases to {args.output}")
    if args.mapping_out:
        print(f"Wrote evaluator-only mapping to {args.mapping_out}")


if __name__ == "__main__":
    main()
