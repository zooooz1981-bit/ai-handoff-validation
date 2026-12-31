# Issue #5 Blind Evaluation Protocol V1.1 — Arbitration and Seal

Status: Candidate protocol. Muse must confirm the sealed-key commitment and acceptance gates before the key/threshold are treated as frozen. No semantic model run is authorized by this document alone.

## 1. Scope
25 cases: nine CQ-FI regression cases plus sixteen semantic challenge cases. The evaluated model receives only the model-facing blind fixture and fixed prompt. It must not receive the evaluator mapping, gold key, Muse adjudication notes, rubric rationale or previous model outputs.

## 2. Gold-key governance
- Keep the 25-case gold key outside the public repository.
- Gold key must record each atomic claim, claim_type, claim_target, evidence_status, speaker/provenance, exact source locator, rationale, fidelity defect and severity.
- Preserve Muse's arbitration: accept the per-case determinations; split case 009 into attribution and opinion and mark the fidelity defect; retain UNVERIFIED for 019, 020 and 022.
- Gold key status sequence: DRAFT -> ARBITRATED -> SEALED_CANDIDATE -> MUSE_CONFIRMED -> FROZEN.
- Do not call the key frozen or confirmed before Muse explicitly verifies the commitment and confirms that the retained key matches it.
- Public repository may contain only a commitment manifest: artifact ID, version, case count, algorithm, digest, creation timestamp, rubric/protocol versions and status. Never publish the salt or gold payload.
- Commitment construction: SHA-256 over UTF-8 salt, one LF byte, then canonical UTF-8 JSON payload (keys sorted lexicographically, compact separators, Unicode unescaped). Store the salt only with the private sealed key. The commitment must be independently recomputed from the retained private artifact before Muse confirmation.
- Any change to the key or salt invalidates the commitment and requires a new version/digest.

## 3. Compound claims and ambiguity
Apply the decomposition, aggregation and AMBIGUOUS scoring rules in CLASSIFICATION-BLIND-SCORING-RUBRIC-V1.1.md. Score every atomic claim before aggregating to case level. No majority vote and no averaging away a failed component.

## 4. Candidate threshold
Use the V1.1 candidate acceptance gates in the rubric. Muse must confirm them before the first blind model run. Do not tune thresholds after inspecting model outputs. If thresholds change after any run, version the protocol and rerun under a newly frozen specification.

## 5. Blind execution
- One case per independent run.
- Same fixed prompt and output contract for every model.
- At least two independently version-identified models; record exact provider/model/version and run timestamp with timezone.
- Save raw output unchanged; record prompt hash, fixture commit SHA, raw-output hash, evaluator ID and execution errors.
- Evaluators score independently before seeing one another's scores or the gold key. Preserve both score sheets and all disagreement records.
- Adjudicate disagreements with explicit rule, source evidence, rationale and resulting version changes.

## 6. Stop conditions
Stop if the key commitment cannot be recomputed, Muse does not confirm the sealed artifact, source locators fail, evaluator independence is compromised, or a material rule remains ambiguous. No next issue/item may begin until Issue #5 acceptance criteria are met. Do not alter any pre-existing schedule or thread.
