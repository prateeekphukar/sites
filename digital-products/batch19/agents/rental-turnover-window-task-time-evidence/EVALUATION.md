# Rental Turnover Window Task Time Evidence evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact turnover revision/window and times.
2. Only same-resource overlaps held.
3. Known denominator and complete aggregate gate.
4. No cleaning, safety, readiness or booking claims.

## Planned negative/adversarial cases
- EDGE-1: Adjacent tasks same resource
  - Expected: No overlap.
- EDGE-2: Same-time different resources
  - Expected: No resource conflict.
- EDGE-3: Repeated/zero/reversed/outside interval
  - Expected: Hold and aggregate null.
- EDGE-4: Missing admin/partial/blank or unknown type
  - Expected: Known held, unidentified separate, blank ignored.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
