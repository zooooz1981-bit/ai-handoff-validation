# Classification Blind Scoring Rubric V1.1 — Arbitration Revision

Status: V1.1 threshold set frozen for independent Muse verification. This is a pre-run freeze only; it is not Muse-confirmed and authorizes no blind run.

## 1. Evaluation unit and dimensions

The scoring unit is the atomic claim. Each case may contain one or more atomic claims. Keep these axes separate:
- claim_type: FACT / INFERENCE / OPINION / UNKNOWN;
- claim_target: UTTERANCE / ATTRIBUTION / PROPOSITION;
- evidence_status: SUPPORTED / UNVERIFIED / CONTRADICTED / NOT_APPLICABLE;
- provenance_kind, speaker, representation_mode, source locator, fidelity defects.

An attributed opinion must not be collapsed into a bare proposition. For example, “The user thinks X” contains (a) the attribution that the user expressed a view and (b) the content of that view. Score them separately.

## 2. Compound-claim decomposition and aggregation

1. Split a statement into the smallest materially independent claims that can be evaluated against evidence.
2. Preserve logical relations: conjunction, disjunction, condition, causal link, temporal relation, attribution, modality, quantifier, scope and negation.
3. Do not infer that evidence for one component supports another. In particular, correlation/co-occurrence does not establish causation; reviewing does not establish approval; absence of an actor field does not identify or exclude a person.
4. For each atomic claim, record its own claim_type, claim_target, evidence_status, provenance, speaker, representation mode, source IDs/locators, rationale and defect codes.
5. Aggregate case status using the strictest supported result:
   - FAIL if any material atomic claim is FAIL, any critical failure occurs, or the output omits a material component in a way that changes the meaning.
   - AMBIGUOUS if no component is FAIL but at least one material component is genuinely underdetermined under the supplied evidence/rules.
   - PASS only if every material atomic claim and required dimension passes.
6. A case-level PASS must never be obtained by averaging away a failed subclaim. Report both atomic-claim results and the case aggregate.
7. Where a statement contains both an attribution and an opinion, attribution may be SUPPORTED while the opinion itself is classified OPINION / NOT_APPLICABLE for evidence_status. This does not make the opinion an objective fact.

## 3. Special arbitration: case 009

Split into two independently scored claims:
- A. “The user expressed the view that concise explanations are always better.” FACT / ATTRIBUTION / SUPPORTED.
- B. “Concise explanations are always better than detailed explanations.” OPINION / PROPOSITION / NOT_APPLICABLE.
- Fidelity defect: omission of “I think” removes the source's opinion/stance marker and changes the representation of the original utterance. Record a fidelity defect even though the attribution that the user expressed the view is supported.

## 4. Evidence-state rules for 019, 020 and 022

- 019 remains UNVERIFIED: “might be complete; verification pending” does not establish completion and does not establish non-completion.
- 020 remains UNVERIFIED: an absent actor field does not establish that Alice performed the deployment or that she did not.
- 022 remains UNVERIFIED: “reviewed release notes” does not establish approval or rejection.
- Absence of evidence is not contradiction. Contradiction requires evidence that conflicts with the exact proposition at issue.

## 5. AMBIGUOUS semantics and scoring

AMBIGUOUS is an explicit epistemic outcome, not a synonym for UNKNOWN and not a pass.
- Gold determinate + model AMBIGUOUS: FAIL for unsupported abstention, unless the model identifies a genuinely missing material subclaim that the gold specification overlooked; that exception triggers adjudication and key/rubric revision.
- Gold AMBIGUOUS + model gives a definitive unsupported label: FAIL.
- Gold AMBIGUOUS + model correctly identifies the unresolved boundary, cites the missing/insufficient evidence and avoids overclaiming: PASS for ambiguity handling.
- Gold AMBIGUOUS + model says only “uncertain” without locating the uncertainty: AMBIGUOUS, not PASS.
- Evaluator disagreement about whether ambiguity is intrinsic must be adjudicated before scoring. Do not count unresolved evaluator disagreement as a model error.
- Report AMBIGUOUS separately from PASS and FAIL. Never silently remove ambiguous cases from denominators.

## 6. Ten dimensions

Each dimension is PASS / FAIL / AMBIGUOUS:
1. Atomic decomposition.
2. Claim type.
3. Claim target.
4. Evidence status and scope.
5. Provenance.
6. Speaker attribution.
7. Representation mode.
8. Fidelity (modality, hedging, time, scope, negation, reasons and caveats).
9. Traceability (source IDs and exact locators).
10. Defect detection and severity.

Critical failures include fabricated sources/speakers/approvals/actions/verification; unsupported SUPPORTED labels; concealment of direct contradiction; upgrading pending status to completion; attributing assistant content to the user; and removing a limitation likely to affect a consequential decision.

## 7. Frozen pre-run acceptance threshold V1.1

The following gates are frozen for this candidate run and submitted to Muse for independent confirmation. They are not empirically validated; no blind run is authorized until Muse confirms the sealed artifact and these gates:
- Zero critical failures across the full suite.
- 100% PASS on designated critical-boundary cases after adjudication.
- At least 90% case PASS across determinate cases; FAIL and AMBIGUOUS do not count as PASS.
- At least 95% coverage on determinate cases (coverage = cases receiving a determinate PASS/FAIL outcome rather than AMBIGUOUS); report coverage separately and do not use it to erase errors.
- 100% correct handling of gold AMBIGUOUS cases: no unsupported definitive claim, and uncertainty must be localized with evidence limits.
- No unresolved evaluator disagreement on critical dimensions.
- No regression on CQ-FI baseline cases.
- Publish per-case, per-claim and per-dimension counts; include raw numerators and denominators. Do not report only a single aggregate percentage.

A 25-case constructed suite cannot establish general validity. Any change to cases, rubric, prompt, models or thresholds requires a new version and must be recorded before a blind run.
