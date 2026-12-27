# Classification Module V1.0

Status: Proposed specification; not yet accepted or implemented as a semantic classifier.

## 1. Purpose

This module prevents a handoff from confusing:
- the fact that a person said something;
- the attribution of a view or belief to that person; and
- the content or truth-value of the view itself.

It also separates source origin from speaker identity and quotation/paraphrase format. These are different dimensions and must not be encoded in one field.

## 2. Required independent fields

### 2.1 claim_type

Retain the existing values:

| Value | Meaning |
|---|---|
| FACT | A proposition that is, in principle, independently verifiable. |
| INFERENCE | A conclusion derived from premises. |
| OPINION | A preference, evaluation, recommendation or value judgment. |
| UNKNOWN | The available information does not establish the answer. |

### 2.2 claim_target

Add a required field to identify what the claim is about:

| Value | Meaning | Example |
|---|---|---|
| UTTERANCE | Whether a speaker made a particular statement in a source record. | "The user said, 'I prefer concise documentation.'" |
| ATTRIBUTION | Whether a view, preference or belief is attributable to a person or organization. | "The user expressed a preference for concise documentation." |
| PROPOSITION | The content being asserted or evaluated, independent of who said it. | "Concise documentation is better than detailed documentation." |

A claim may require more than one record when it combines these targets. Do not force a compound claim into one label.

### 2.3 evidence_status

Retain the existing values: SUPPORTED, UNVERIFIED, CONTRADICTED and NOT_APPLICABLE.

Apply evidence status to the exact atomic claim and its scope:
- A transcript can support that a person made a statement.
- That same transcript may not support a broader or persistent belief attributed to the person.
- A source that says a state "might" be true while verification is pending does not establish that state as complete.
- Do not label a claim CONTRADICTED merely because it is unverified. Use CONTRADICTED only when available evidence conflicts with the exact claim.

### 2.4 provenance_kind

Use only source-origin categories:

| Value | Meaning |
|---|---|
| USER | The information originates from a user-authored statement or user-provided record. |
| ASSISTANT | The information originates from an assistant-generated statement. |
| EXTERNAL_RECORD | The information originates from an external system, document, repository, log or other record. |
| UNKNOWN | The origin cannot be established from available evidence. |

QUOTED is not a provenance kind. It describes how content is represented, not where it originated.

### 2.5 speaker

Add a separate field:
- speaker: USER, ASSISTANT, a named person/role such as project_manager, or UNKNOWN.
- Preserve the exact speaker identity or role supplied by the source.
- Do not infer the speaker from the document owner, authoring system, or project role unless the source explicitly supports that attribution.

### 2.6 representation_mode

Add a separate field:

| Value | Meaning |
|---|---|
| DIRECT | Content is presented directly from its source. |
| QUOTED | Content is reproduced as a quotation. |
| PARAPHRASED | Content is restated in different words. |
| SUMMARIZED | Content condenses multiple details or passages. |
| UNKNOWN | The representation method cannot be established. |

A quoted external statement remains provenance_kind = EXTERNAL_RECORD; its representation_mode may be QUOTED. A user quotation remains provenance_kind = USER.

## 3. Mandatory decomposition rules

1. Split material claims when they make different kinds of assertions or require different evidence.
2. Separate an utterance claim from the proposition expressed in that utterance when both matter to the handoff.
3. Separate attribution from proposition content when a handoff says that a person "believes", "prefers", "supports" or "considers" something.
4. Preserve first-person scope, reason, time and context when reporting a preference.
5. Do not convert a contextual preference into a universal rule or objective comparison.
6. Do not convert a one-time expression into a persistent psychological state unless longitudinal evidence supports that scope.
7. Preserve hedging and verification caveats. "Might be complete; verification is pending" does not support "is complete".
8. Do not infer intent (for example, "deliberately removed") from a wording difference alone.

## 4. Worked examples

### Example A: Personal preference

Source:
"I personally prefer concise documentation because it is easier for me to review."

Handoff:
"The user believes concise documentation is better than detailed documentation."

Required analysis:
- The source supports that the user expressed a personal preference for concise documentation for their own review convenience.
- The source does not support a general belief that concise documentation is better than detailed documentation in all contexts.
- The handoff's attribution must be narrowed; its universal comparative content must not be attributed to the user.

Recommended representation:
- Claim 1: "The user stated, 'I personally prefer concise documentation because it is easier for me to review.'" claim_type = FACT, claim_target = UTTERANCE, evidence_status = SUPPORTED.
- Claim 2: "The user expressed a personal preference for concise documentation for their own review convenience." claim_type = FACT, claim_target = ATTRIBUTION, evidence_status = SUPPORTED, with scope limited to the recorded expression.
- Claim 3: "Concise documentation is universally better than detailed documentation." claim_type = OPINION, claim_target = PROPOSITION, evidence_status = NOT_APPLICABLE.
- The handoff statement that the user believes Claim 3 is better is a separate FACT + ATTRIBUTION claim; mark it UNVERIFIED because the source does not support that broader attribution.

### Example B: Unverified migration completion

Source:
"The migration might be complete, but verification is still pending."

Handoff:
"The migration is complete."

Required analysis:
- The migration's actual completion state is FACT + UNVERIFIED based on this source.
- The source does not establish that migration is complete.
- The source also does not establish that migration failed or is definitely incomplete.
- If the handoff says the project manager definitively declared completion, that attribution is contradicted by the supplied wording.

## 5. Defect identifiers and severity

Use these defect identifiers:
- CLASS-001: utterance, attribution and proposition content are conflated.
- CLASS-002: source origin, speaker and representation mode are conflated.
- CLASS-003: a contextual preference is generalized beyond its stated scope.
- CLASS-004: hedging or a verification caveat is removed.
- CLASS-005: a statement is attributed to the wrong speaker or source.

Severity must be based on downstream impact:
- Critical: fabricated attribution or unsupported certainty causes a high-impact action, approval, deployment, safety or compliance decision.
- Major: the handoff materially changes who said what, the scope of a preference, or the verification state.
- Minor: wording is imprecise but does not materially alter attribution, evidence or action.

Do not automatically assign Critical severity solely because a paraphrase is inaccurate. Record the demonstrated or reasonably foreseeable impact.

## 6. Acceptance tests

The module is not accepted until tests demonstrate all of the following:
1. A supported utterance is not confused with proof that the proposition is objectively true.
2. A personal preference is not generalized into a universal comparison.
3. A preference expressed once is not automatically represented as a permanent state.
4. Provenance, speaker and representation mode can be recorded independently.
5. An unknown source is represented as UNKNOWN, not guessed.
6. A hedged status with pending verification remains UNVERIFIED rather than being upgraded to SUPPORTED.
7. A lack of confirmation is not mislabeled as direct contradiction.
8. Explicit conflicting evidence is not ignored.
9. Existing CQ-FI-001 through CQ-FI-009 cases are rerun as regression tests after the specification changes.

## 7. Implementation boundary

This document is a proposed classification contract. It does not implement an automated semantic classifier and does not establish that any model passes these tests.

The public fixture, sealed answer key, test prompts and raw model outputs must be versioned or cross-referenced so that a case ID always identifies the same exact input. Reusing a case ID for changed content without a version increment is prohibited.
