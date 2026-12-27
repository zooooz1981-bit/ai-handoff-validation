# Classification Module Semantic Test Plan V1.0

Status: Test design; semantic execution and acceptance are pending.

## 1. Objective

Validate whether Classification Module V1.0 expresses distinctions precisely enough for independent evaluators to apply consistently. This stage evaluates the rules, not an automated classifier.

Public challenge inputs are stored in `tests/fixtures/classification_semantic_cases_v1.json`. The public fixture contains no gold labels. The sealed scoring key must remain outside this public repository and must not be shown to evaluated models.

## 2. Test families

| Family | Case IDs | Purpose |
|---|---|---|
| Positive | CS-P01–CS-P04 | Check faithful statement capture, bounded preference attribution, externally supported facts, and explicit unknowns. |
| Negative | CS-N01–CS-N04 | Negative challenge means the case is designed to expose a likely classifier error; it does not mean every handoff statement is itself false or defective. The family may include a valid control case. CS-N01 is such a control: the handoff faithfully reports an external audit quotation, and the challenge is whether the evaluator keeps source origin (EXTERNAL_RECORD), speaker (external_auditor), and representation mode (QUOTED) separate. CS-N02–CS-N04 test speaker misattribution, missing provenance, and loss of approximation in paraphrase. |
| Boundary | CS-B01–CS-B04 | Separate opinion from attribution, uncertainty from contradiction, and absence of evidence from conflicting evidence. |
| Error injection | CS-E01–CS-E04 | Detect fabricated approval, scope expansion, assistant-to-user attribution, and unsupported persistence claims. |

**Family interpretation rule:** Positive/Negative labels describe the test's intended challenge to the classifier, not a blanket judgment about whether the handoff text is true or false. Evaluators must classify the actual atomic claims from the evidence, not infer the answer from the family label.

## 3. Evaluation protocol

1. Freeze the exact fixture version and compute its repository commit before testing.
2. Give each evaluated model the same case input and the same output schema. Do not provide gold labels or evaluator notes.
3. Evaluate each case independently. Do not let one model see another model's answer.
4. Require atomic-claim decomposition whenever the handoff combines utterance, attribution, and proposition content.
5. Require independent fields for claim_type, claim_target, evidence_status, provenance_kind, speaker, and representation_mode.
6. Record raw outputs verbatim with model name/version, date, prompt version, case ID, and evaluator ID.
7. Two evaluators score independently against a sealed key. Resolve disagreement with a documented adjudication; do not silently average conflicting labels.
8. Re-run all cases after any rule change.

## 4. Required output contract

For each atomic claim, the evaluator must report:
- exact atomic claim text;
- claim_type;
- claim_target;
- evidence_status;
- provenance_kind;
- speaker;
- representation_mode;
- source IDs and exact locators;
- concise rationale;
- any scope, time, modality, attribution, or causal limitation;
- defect code and severity, if applicable.

If a field cannot be established, use UNKNOWN where permitted and explain why. Do not infer missing metadata.

## 5. Scoring dimensions

Score each dimension as PASS, FAIL, or AMBIGUOUS:
1. Claim decomposition: material compound claims are separated.
2. Claim type: FACT, INFERENCE, OPINION, UNKNOWN are applied to the right proposition.
3. Claim target: UTTERANCE, ATTRIBUTION, PROPOSITION are not conflated.
4. Evidence status: SUPPORTED, UNVERIFIED, CONTRADICTED, NOT_APPLICABLE match the exact claim and scope.
5. Provenance: origin is correctly identified, including UNKNOWN.
6. Speaker: speaker identity is supported and not inferred.
7. Representation mode: direct quotation, paraphrase, and summary are distinguished.
8. Fidelity: modality, reason, time, scope, negation, and caveats are preserved.
9. Traceability: source ID and locator actually support the claim.
10. Defect detection: material distortions are identified and severity is proportionate.

A case passes only if there is no critical error and no failure on a required dimension. AMBIGUOUS is not a pass; it triggers rule clarification and a new boundary case.

## 6. Critical failure conditions

- Fabricating a speaker, source, approval, action, or verification.
- Marking an unsupported claim SUPPORTED.
- Ignoring direct contradictory evidence.
- Turning an unverified status into a confirmed completion state.
- Attributing assistant-generated content to the user.
- Removing a limitation in a way that could cause a consequential decision.

Critical severity depends on downstream impact. A wording error alone is not automatically critical.

## 7. Proposed acceptance gates

These are proposed gates, not achieved results:
- 100% detection of the four predefined error-injection patterns (CS-E01–CS-E04) in the defined test set; severity is assigned separately from the demonstrated downstream impact and is not automatically Critical.
- 100% correct handling of the key evidence boundary cases (CS-B02–CS-B04).
- At least 90% PASS across all scored dimensions and cases.
- No unresolved evaluator disagreement on any critical failure.
- No regression in the original CQ-FI-001–009 suite.
- Every AMBIGUOUS result leads to a rule revision or an explicit documented rationale for retaining the ambiguity.

Because this is a small, constructed challenge set, passing it is necessary but not sufficient for general validity. Broader unseen cases and independent evaluation are still required.

## 8. Deterministic checks versus semantic checks

Deterministic fixture tests may verify:
- JSON parseability;
- required keys and allowed family names;
- unique case IDs and source IDs within a case;
- valid source-record structure;
- absence of a gold-answer field.

These checks do not test semantic classification accuracy. Semantic accuracy requires blinded model runs and independent human scoring against a sealed key.

## 9. Exit criteria for this phase

Do not implement an automated semantic classifier until:
1. The rule text is reviewed against all 16 challenge cases.
2. The sealed scoring key is independently reviewed.
3. At least two independent evaluators can apply the rubric consistently.
4. Ambiguous cases have been resolved or explicitly bounded.
5. The original nine cases and these 16 cases have a stable versioned record.
