# Workout External Load Volume Reconcile evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact context and compatible mass unit.
2. Complete set evidence and explicit zero.
3. Correct load×reps and signed difference.
4. No personal fitness, health or advice.

## Planned negative/adversarial cases
- EDGE-1: Load zero × reps
  - Expected: Explicit zero contributes zero, null held.
- EDGE-2: Mixed unit/revision or duplicate set
  - Expected: Hold, no conversion.
- EDGE-3: Missing/extra set
  - Expected: Aggregate null.
- EDGE-4: Known set missing admin, partial/blank/unknown
  - Expected: Known denominator retained; partial separate, blank ignored.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
