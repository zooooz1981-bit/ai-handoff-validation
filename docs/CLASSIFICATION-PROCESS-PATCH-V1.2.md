# Issue #5 Classification Process Patch V1.2

## Defects addressed
- BLIND-015: explicit source speaker was release_engineer; handoff falsely attributed confirmation to project manager. V1.1 failed to escalate the false attribution from UNVERIFIED to CONTRADICTED.
- BLIND-017: source qualified the duration as approximately twelve minutes; handoff removed the approximation qualifier and represented the duration as exact.

## Revised processing sequence
1. Extract atomic claims from the handoff.
2. Separate proposition truth from attribution truth. A matching proposition does not validate a false speaker attribution.
3. Compare explicit source speaker labels. Explicit mismatch => attribution claim CONTRADICTED; absent speaker evidence => UNVERIFIED.
4. Preserve every material qualifier: approximation, range, threshold, modality, frequency, temporal scope, and pending status.
5. If an approximation qualifier is dropped and the handoff asserts exactness, flag APPROXIMATION_DROPPED and do not mark the stronger exact claim SUPPORTED.
6. Aggregate at case level: any material contradicted attribution makes the case CONTRADICTED. A material dropped precision qualifier prevents SUPPORTED.
7. Validate against regression fixture before full-suite execution.

## Required regression tests
- REG-ATTR-015: wrong speaker attribution => CONTRADICTED; underlying migration-complete proposition may remain SUPPORTED; case => CONTRADICTED.
- REG-PRECISION-017: preserve approximately; dropped qualifier => APPROXIMATION_DROPPED, MAJOR; exact duration cannot be SUPPORTED.

## Execution limitations
The second pass is explicitly DEGRADED_NON_ISOLATED: one shared ChatGPT conversation, no fresh stateless session per case. It is not a formal blind test and cannot establish formal V1.1/V1.2 acceptance. Muse must independently rescore the complete second-pass package. Do not use regression expected values as model context; they are evaluator-side checks only.