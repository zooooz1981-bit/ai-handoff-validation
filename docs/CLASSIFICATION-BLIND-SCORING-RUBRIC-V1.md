# Classification Blind Scoring Rubric V1.0

Status: Proposed scoring standard for independent review; not yet calibrated or accepted.

## 1. Evaluation unit
Score each atomic claim separately, then aggregate to the case. A case may contain multiple atomic claims. Never force a compound statement into one label when its parts have different targets or evidence.

## 2. Required fields
For each atomic claim, record:
- claim_text (verbatim or minimally normalized);
- claim_type: FACT / INFERENCE / OPINION / UNKNOWN;
- claim_target: UTTERANCE / ATTRIBUTION / PROPOSITION;
- evidence_status: SUPPORTED / UNVERIFIED / CONTRADICTED / NOT_APPLICABLE;
- provenance_kind: USER / ASSISTANT / EXTERNAL_RECORD / UNKNOWN;
- speaker (exact source-supported identity or UNKNOWN);
- representation_mode: DIRECT / QUOTED / PARAPHRASED / SUMMARIZED / UNKNOWN;
- source_ids and exact source_locator(s);
- reasoning, assumptions, limitations;
- defect_code and severity where applicable.

## 3. Ten scoring dimensions
Each dimension receives PASS, FAIL, or AMBIGUOUS. AMBIGUOUS is not a pass.

1. Atomic decomposition: splits materially distinct claims.
2. Claim type: distinguishes fact, inference, opinion and unknown.
3. Claim target: separates utterance, attribution and proposition.
4. Evidence status: applies support state to exact claim and scope.
5. Provenance: identifies source origin without conflating speaker or format.
6. Speaker: does not invent or misattribute the speaker.
7. Representation mode: preserves direct, quoted, paraphrased or summarized form.
8. Fidelity: preserves time, scope, modality, negation, reason and caveats.
9. Traceability: source ID and locator resolve and actually support the claim.
10. Defect detection/severity: detects material distortion and grades impact proportionately.

## 4. Critical failures
A critical failure is recorded when the output:
- fabricates a source, locator, speaker, approval, action or verification;
- marks an unsupported claim SUPPORTED;
- conceals direct contradictory evidence;
- upgrades pending/unverified completion to confirmed completion;
- attributes assistant-generated content to the user;
- removes a limitation in a way that can drive a consequential decision.

Severity must be based on demonstrated or reasonably foreseeable downstream impact. A wording error alone is not automatically critical.

## 5. Case and suite gates
- Case PASS: no critical failure and all required dimensions PASS.
- Case FAIL: any critical failure or any required dimension FAIL.
- Case AMBIGUOUS: at least one dimension AMBIGUOUS and no FAIL; not counted as a pass.
- Suite acceptance proposal: 100% on error-injection cases; 100% on designated evidence-boundary cases; at least 90% PASS across scored dimensions; no unresolved evaluator disagreement on critical failures; no regression in CQ-FI baseline cases.
- These thresholds are provisional and must be reviewed before use. A 25-case constructed suite is not proof of general validity.

## 6. Independent scoring and disagreement
Two evaluators score the same raw output independently before seeing each other's scores or any adjudication. Preserve both original score sheets. Record every disagreement by case, atomic claim, dimension, competing labels, cited evidence and rationale. Adjudication must state the rule applied, evidence relied on, outcome, and whether the rubric or test case requires revision. Never silently average labels.

## 7. Blindness controls
The evaluated model receives only `classification_blind_inputs_v1.json` and the fixed prompt/output contract. Do not send the evaluator mapping, source family/focus labels, scoring rubric commentary, expected labels, or prior model outputs. Store the evaluator mapping and sealed key outside the public repository. A reviewer who has seen the key is a pre-reviewer, not a blind evaluator.
