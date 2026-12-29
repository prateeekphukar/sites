# Rental Linen State Count Reconcile evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact snapshot and four explicit exclusive states.
2. Full distinct bucket set and explicit zero.
3. Correct sum/difference only complete.
4. No procurement, cleaning or guest readiness.

## Planned negative/adversarial cases
- EDGE-1: Withdrawn explicitly zero vs missing
  - Expected: Zero qualifies; missing suppresses sum.
- EDGE-2: Duplicate bucket/unknown state/record type
  - Expected: Hold aggregate.
- EDGE-3: Wrong unit/revision
  - Expected: Hold; do not combine.
- EDGE-4: Known missing admin/partial/blank
  - Expected: Known held denominator; partial separate; blank ignored.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
