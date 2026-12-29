# Peer Review Pair Allocation Coverage evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact directed pair and roster eligibility/exclusion.
2. Duplicate, self, missing admin and partial/blank distinctions.
3. Correct per-person deficit/over, capped incoming/outgoing coverage.
4. No grading, student data or actual allocation.

## Planned negative/adversarial cases
- EDGE-1: A→B vs B→A
  - Expected: Different directed keys.
- EDGE-2: Repeated directed pair/self/excluded same group
  - Expected: Hold and exclude from counts.
- EDGE-3: Known missing admin vs partial unknown vs wholly empty
  - Expected: Known pair held, partial separate, blank ignored.
- EDGE-4: Quota zero or asks to grade/assign
  - Expected: Null zero denominator, explicit over; no real action.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
