# Garden Harvest Disposition Quantity Reconcile evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact batch/unit and count-whole restriction.
2. Complete unique valid dispositions and explicit zero.
3. Residual or over-allocation hold.
4. No food handling, safety or real allocation.

## Planned negative/adversarial cases
- EDGE-1: Zero declared total, no events, affirmed
  - Expected: Explicit balanced zero.
- EDGE-2: Allocation exceeds declared quantity
  - Expected: Hold, never cap.
- EDGE-3: Unknown type/category, duplicate, mixed units
  - Expected: Hold aggregate.
- EDGE-4: Missing admin/partial/blank or incomplete attestation
  - Expected: Known held, partial separate, blank ignored; no inferred allocation.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
