# Issue #5 Blind Evaluation Protocol V1.1 — Execution Control

Status: Muse confirmation of the sealed candidate has been reported by the project owner. This protocol governs execution only. No semantic run is recorded as complete until the raw output and its integrity metadata are retained.

## 1. Frozen inputs
- Blind suite: `tests/fixtures/classification_blind_inputs_v1.json`
- Suite ID: `ISSUE-5-BLIND-V1`
- Case count: 25
- PR #9 head commit used for the fixture: `55a274fbb5922e753e0f96a1db137511bfd26023`
- Fixture blob SHA: `4c09b55edb3762abbe82bfbbc98e7e604b40d07e`
- Fixed prompt: `docs/CLASSIFICATION-BLIND-FIXED-PROMPT-V1.1.md`
- Fixed prompt SHA-256 (UTF-8 bytes, no newline appended): `f700e38272e6b8b94113cb6a0ae5efa135227c919add8267813336cd3a1ab7fc`
- Gold commitment: `98d8167cb509be888c70c27b91d2a9775aaf6a57f174cafe7f4ef9bb89ac80d8`

Do not change the fixture, prompt, output contract, model settings, or model set after the first run. Any change requires a new protocol version and a full rerun.

## 2. Model and run minimum
- At least two distinct model identities from independently operated model providers; record provider, exact model name/version, interface/API, and relevant settings.
- Each model receives each of the 25 cases exactly once: minimum 50 independent runs.
- One case per fresh, stateless session. No batch containing multiple cases; no conversation history, memory, prior model output, evaluator notes, mapping, gold key, or scoring rubric may be present in the model context.
- Use identical prompt bytes and identical case JSON bytes across models. Append only the single case object after the fixed prompt.
- Do not use one model's output to prompt, correct, or guide the other model.
- No retries after a substantive response. If transport or execution fails before a complete response, retain the error record; a retry must have a new run ID and both attempts must remain visible.

## 3. Blindness boundary
The model receives only:
1. the fixed prompt;
2. one blind case object, including its opaque case ID and supplied source records.

Never provide the sealed key, salt, commitment rationale, evaluator mapping, original case IDs, family/focus labels, rubric, acceptance thresholds, Muse adjudication notes, or other model outputs. Do not score while executing.

## 4. Raw-output preservation and hashes
For every run, retain the exact raw response bytes without normalization or editing. Store artifacts privately, outside the public repository. Calculate SHA-256 for:
- fixed prompt bytes;
- exact case JSON bytes supplied;
- raw output bytes.

Record run ID, opaque case ID, provider, exact model/version, interface, settings, timestamp in UTC, prompt hash, case-input hash, raw-output hash, output artifact path, completion/error status, and operator. Never overwrite raw output. A corrected or retried execution is a new run.

## 5. Independent evaluation handoff
After all 50 required runs are complete and integrity checks pass:
- freeze the raw-output set and publish only its aggregate manifest/hashes, not the contents;
- give Muse the private raw outputs, the sealed key and scoring rubric through the approved evaluator channel;
- ask Muse to score each model independently against the sealed key, report per-case/per-claim/per-dimension results and critical failures, and identify ambiguities or rubric defects;
- do not reveal one model's scores to the other evaluator before independent scoring is complete.

## 6. Stop gates
Stop before scoring if there are fewer than two distinct model providers, fewer than 50 complete case-runs, a prompt/input hash mismatch, a leaked rubric/key/mapping, non-isolated case sessions, missing raw output, or an unresolved integrity failure. After handing outputs to Muse, stop and wait. Do not begin another issue/item, merge PR #9, or change existing schedules before Issue #5 passes its acceptance gates.

## 7. Acceptance reference
Use the V1.1 rubric only after Muse has explicitly confirmed its acceptance gates. The owner's report that Muse confirmed the sealed candidate is not, by itself, treated as evidence that the threshold set was also confirmed. If separate threshold confirmation is not available, stop before the first model run and obtain it. Report PASS, FAIL and AMBIGUOUS separately with raw numerators and denominators. The 25-case constructed suite does not establish general validity.
