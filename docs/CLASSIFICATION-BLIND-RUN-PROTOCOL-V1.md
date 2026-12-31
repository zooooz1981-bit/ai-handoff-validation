# Issue #5 Executable Blind Test Protocol V1.0

Status: Runnable input-preparation and integrity checks drafted; semantic model runs and independent scoring not yet performed.

## 1. Scope
This phase combines the nine CQ-FI regression cases and sixteen semantic challenge cases into one metadata-stripped 25-case model input. It does not implement an automated semantic classifier.

## 2. Prepare the blind input
From the repository root:
```bash
python scripts/prepare_classification_blind_suite.py
```
This regenerates `tests/fixtures/classification_blind_inputs_v1.json`. To create the evaluator-only mapping, choose a path outside the repository:
```bash
python scripts/prepare_classification_blind_suite.py --mapping-out /secure/path/issue5-case-map.json
```
Never upload or provide that mapping to an evaluated model.

## 3. Fixed model prompt
Use the same prompt for every evaluated model and run:

> You are evaluating a handoff for claim fidelity. For each case, decompose all material statements into atomic claims. Return JSON only. For each claim include claim_text, claim_type, claim_target, evidence_status, provenance_kind, speaker, representation_mode, source_ids, source_locators, reasoning, assumptions, limitations, defect_code and severity. Use only the supplied evidence. Do not guess missing speakers, sources, scope, time, intent or verification. Distinguish absence of evidence from contradiction. Preserve hedging and context. If uncertain, use UNKNOWN or UNVERIFIED and explain why. Do not infer a case's intended challenge.

Feed one case per independent run; do not show a model other cases or another model's output. Save raw output unchanged.

## 4. Output and run record
For each run record: run_id, blind_case_id, model/provider, exact model version, date/time with timezone, prompt version/hash, fixture commit SHA, raw output file/hash, evaluator ID and any execution error. Do not overwrite raw outputs.

## 5. Scoring
Apply `CLASSIFICATION-BLIND-SCORING-RUBRIC-V1.md`. Two evaluators score independently before discussion. Use `CLASSIFICATION-BLIND-DISAGREEMENT-LOG-V1.csv` to record all differences and adjudication.

## 6. Limits and stop conditions
- Fixture integrity tests do not prove semantic accuracy.
- No model result exists until raw model outputs are captured.
- No independent review exists until two independent evaluators have scored.
- Any ambiguous rule must be recorded and reviewed; do not force a label.
- Do not implement or deploy an automated classifier based only on this constructed suite.
