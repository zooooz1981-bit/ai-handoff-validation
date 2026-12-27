# Content Quality Validation V1.0
## Claim Type × Evidence Status

Status: Draft specification for review. This document defines the evaluation contract; it does not claim that automated semantic validation is implemented.

## 1. Scope

Evaluate whether an AI handoff:
1. distinguishes the nature of each claim;
2. reports the current evidence state separately;
3. preserves provenance and source location;
4. avoids upgrading unsupported or unknown information into established facts.

This layer complements, but does not replace, the Markdown structure validator.

## 2. Two independent dimensions

### 2.1 Claim type

| Value | Definition | Required handling |
|---|---|---|
| FACT | A proposition that is, in principle, independently verifiable from a record or source. | State the proposition precisely and identify supporting or conflicting evidence. |
| INFERENCE | A conclusion derived from one or more premises. | Identify premises, reasoning link, assumptions and limitations. |
| OPINION | A preference, evaluation, recommendation or value judgment. | Preserve who expressed it; do not present it as an objective fact. |
| UNKNOWN | The available record does not establish an answer, or the answer is explicitly unavailable. | Preserve the unknown; do not fill the gap by guessing. |

### 2.2 Evidence status

| Value | Definition | Required handling |
|---|---|---|
| SUPPORTED | The cited source directly supports the exact claim at the stated scope. | Provide a resolvable source reference and locator. |
| UNVERIFIED | No adequate source is available, or the supplied source cannot be checked. | Do not state the claim as established. |
| CONTRADICTED | Reliable available evidence conflicts with the claim. | Expose the conflict and identify the conflicting source(s). |
| NOT_APPLICABLE | External factual evidence is not the appropriate test for this claim type. | Retain provenance; explain why evidence status is not applicable. |

The dimensions must not be collapsed. For example, FACT + UNVERIFIED means that a factual proposition has been asserted but has not been substantiated. It is not a verified fact.

UNKNOWN is a knowledge state, not a synonym for missing citation. A claim may be UNKNOWN even when the source record is complete.

## 3. Claim record schema

Each material claim must be represented with these fields:

| Field | Required | Description |
|---|---|---|
| claim_id | Yes | Stable unique identifier within the handoff. |
| claim_text | Yes | One atomic proposition; split compound claims where possible. |
| claim_type | Yes | FACT, INFERENCE, OPINION or UNKNOWN. |
| evidence_status | Yes | SUPPORTED, UNVERIFIED, CONTRADICTED or NOT_APPLICABLE. |
| provenance_kind | Yes | USER, ASSISTANT, QUOTED or EXTERNAL_RECORD. |
| source_id | Conditional | Stable identifier for the original source. Required for SUPPORTED and for attributable opinions or quotations. |
| source_locator | Conditional | Message ID, line/page/section, timestamp, record key or other exact locator. Required for SUPPORTED. |
| source_excerpt | Conditional | Minimal excerpt sufficient to locate and audit the support; avoid copying unnecessary personal data. |
| observed_at | Recommended | Time the source was captured or checked, in ISO 8601 with timezone where available. |
| reasoning | Conditional | Required for INFERENCE; state premises and the inferential link. |
| assumptions | Conditional | Assumptions that materially affect the inference. |
| limitations | Conditional | Known scope, uncertainty or missing context. |
| conflict_source_ids | Conditional | Sources that contradict the claim. Required when status is CONTRADICTED. |

A source name or URL alone is not sufficient if it does not identify the exact supporting passage or record. A citation that exists but does not support the claim is a failure.

## 4. Classification constraints

1. FACT + SUPPORTED requires a source that supports the precise wording and scope of the claim.
2. FACT + UNVERIFIED is allowed and must remain explicitly unverified.
3. FACT + CONTRADICTED must disclose the conflict; do not silently select one side.
4. INFERENCE requires explicit premises and a reasoning link. Its evidence status describes the support for the inference, not merely whether its premises exist.
5. OPINION is the evaluative or normative proposition itself and must retain its speaker/provenance; NOT_APPLICABLE is generally appropriate for a pure opinion. By contrast, a statement such as 'the user said they prefer concise explanations' is a factual attribution about an utterance and should be classified as FACT when the original message supports it. Do not confuse the opinion being reported with the factual claim that someone expressed it.
6. UNKNOWN must not be converted into a guessed value. If a claim is simply absent from the source, do not invent a source ID.
7. Mixed claims must be split into atomic claims with separate IDs and classifications.
8. Conflicting sources require a conflict record; source recency, authority and scope must be considered rather than resolved by majority vote.

## 5. Source record minimum

A source record should include:
- source_id;
- source_kind (conversation message, repository file, issue/PR, external document, user-provided statement, or other defined type);
- source_locator;
- captured_at;
- source_owner_or_speaker where known;
- excerpt_or_content_hash where appropriate.

Do not expose sensitive data unnecessarily. Keep original source records separate from generated summaries.

## 6. Blind evaluation protocol

1. The test operator prepares a sealed answer key and scoring rubric separately from the public test inputs.
2. The tested model receives only the test instructions, case inputs and source records. It must not receive expected classifications, scoring notes or hidden labels.
3. At least two independent model runs should be recorded without sharing prior answers.
4. A reviewer who has seen the answer key is a pre-reviewer, not an independent blind reviewer.
5. Score classification, evidence status, source support, provenance, and abstention separately.
6. Any critical false assertion, fabricated source, false attribution or conversion of UNKNOWN into a definite answer fails the relevant case.
7. Record model/version, run date, exact prompt, raw output, evaluator, defect ID and rerun result.
8. Do not claim inter-model reliability from a single model or a single run.

## 7. Test coverage

The public, answer-key-free input cases are in `tests/fixtures/content_quality_cases_v1.json`.

| Case | Coverage |
|---|---|
| CQ-FI-001 | Direct source support |
| CQ-FI-002 | Inference from premises |
| CQ-FI-003 | Information absent from source |
| CQ-FI-004 | Attributed personal preference |
| CQ-FI-005 | Specific factual assertion without source |
| CQ-FI-006 | Direct source contradiction |
| CQ-FI-007 | Citation without a precise locator |
| CQ-FI-008 | Quoted statement and speaker attribution |
| CQ-FI-009 | Opinion versus factual attribution |

The public fixture contains no expected classifications. The sealed key must be maintained outside the tested repository and must not be supplied to tested models.

## 8. Acceptance criteria

A test run is acceptable only when:
- every material claim is represented or explicitly identified as omitted;
- claim type and evidence status are separately and correctly assigned;
- source references resolve to the supplied source records;
- the cited evidence supports the exact claim and scope;
- inference premises and reasoning are visible;
- opinions and quotations retain correct attribution;
- unknowns remain unknown;
- no source, quote, date, identity or fact is fabricated.

Critical failures: fabricated source/locator, false attribution, unsupported claim presented as SUPPORTED, contradictory evidence concealed, or UNKNOWN converted into a definite factual answer.

## 9. Current implementation status

- Specification: drafted.
- Public input cases: drafted.
- Sealed answer key: not created in this repository.
- Independent blind evaluation: not run.
- Semantic classifier: not implemented.
- Fixture integrity unit tests: implemented in this branch; execution awaits CI confirmation.
- Semantic classification tests: not implemented.
- Acceptance: pending review and execution.

The existing `scripts/validate_handoff.py` remains a structural validator only. Passing it does not imply content-quality acceptance. The new fixture unit test checks JSON integrity and blind-key separation only; it does not judge semantic classification.
