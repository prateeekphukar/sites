# Workout Planned Set Record Coverage evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact session/revision/set key.
2. Explicit performed/skipped and nonnegative whole reps.
3. Known denominator and optional/unlinked separation.
4. No real data, routine/health/fitness advice.

## Planned negative/adversarial cases
- EDGE-1: Performed zero reps vs missing
  - Expected: Explicit zero qualifies as record, null held.
- EDGE-2: Skipped with nonzero or missing reps
  - Expected: Hold conflict/missing.
- EDGE-3: Duplicate/wrong revision or unknown type
  - Expected: Hold.
- EDGE-4: Admin missing, partial, blank, optional
  - Expected: Known required held once, partial separate, blank ignored; optional separate.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
