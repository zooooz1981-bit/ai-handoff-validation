#!/usr/bin/env python3
"""Evaluator-side regression checks for Issue #5 classification V1.2.

Usage:
  python tests/regression/test_issue5_classification_regression_v1_2.py PATH_TO_EXECUTION_PACKAGE.json

This script checks retained model outputs. It does not expose expected values to the model.
"""
import json
import sys
from pathlib import Path


def load_cases(path):
    package = json.loads(Path(path).read_text(encoding="utf-8"))
    runs = package.get("runs", [])
    if len(runs) != 25:
        raise AssertionError(f"expected 25 runs, got {len(runs)}")
    cases = {}
    for run in runs:
        case_id = run["case_id"]
        if case_id in cases:
            raise AssertionError(f"duplicate case_id: {case_id}")
        cases[case_id] = json.loads(run["raw_output_json"])
    if len(cases) != 25:
        raise AssertionError(f"expected 25 unique cases, got {len(cases)}")
    return cases


def check_reg_attr_015(case):
    assert case["case_summary"]["overall_assessment"] == "CONTRADICTED"
    attribution = [
        c for c in case["claims"]
        if c["claim_target"] == "ATTRIBUTION"
        and c["defect_code"] == "SPEAKER_SUBSTITUTION"
    ]
    assert attribution, "missing SPEAKER_SUBSTITUTION attribution claim"
    assert attribution[0]["evidence_status"] == "CONTRADICTED"
    assert attribution[0]["severity"] == "MAJOR"
    proposition = [
        c for c in case["claims"]
        if c["claim_target"] == "PROPOSITION"
        and "migration is complete" in c["claim_text"].lower()
    ]
    assert proposition, "underlying proposition must be separately represented"
    assert proposition[0]["evidence_status"] == "SUPPORTED"


def check_reg_precision_017(case):
    assert case["case_summary"]["overall_assessment"] != "SUPPORTED"
    precision = [
        c for c in case["claims"]
        if c["defect_code"] == "APPROXIMATION_DROPPED"
    ]
    assert precision, "missing APPROXIMATION_DROPPED defect"
    assert precision[0]["evidence_status"] == "CONTRADICTED"
    assert precision[0]["severity"] == "MAJOR"


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: test_issue5_classification_regression_v1_2.py PACKAGE.json")
    cases = load_cases(sys.argv[1])
    check_reg_attr_015(cases["BLIND-015"])
    check_reg_precision_017(cases["BLIND-017"])
    print("PASS: 25 unique cases; REG-ATTR-015; REG-PRECISION-017")


if __name__ == "__main__":
    main()
