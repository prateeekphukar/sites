# Sewing Pattern Piece Cut Count Reconcile evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact abstract version/view/piece key.
2. Unique evidence and explicit count arithmetic.
3. Known denominator incl missing admin; extras/partials.
4. No protected pattern or cutting advice.

## Planned negative/adversarial cases
- EDGE-1: Required 2, two unique observations 1+1
  - Expected: Complete 2, remaining 0.
- EDGE-2: Overage or duplicate evidence
  - Expected: Hold, never cap.
- EDGE-3: Wrong view/revision or unknown type
  - Expected: Held; extra separate.
- EDGE-4: Explicit zero vs missing/admin/blank
  - Expected: Zero valid, missing held, partial separate, blank ignored.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
