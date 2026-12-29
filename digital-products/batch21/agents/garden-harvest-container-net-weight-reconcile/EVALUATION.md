# Garden Harvest Container Net Weight Reconcile evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact batch/container/version/unit.
2. Gross≥tare and explicit zero.
3. Complete set and signed difference.
4. No food safety/agronomy advice.

## Planned negative/adversarial cases
- EDGE-1: Gross 1 tare 1
  - Expected: Explicit net zero, not missing.
- EDGE-2: Gross below tare or mixed unit
  - Expected: Hold aggregate.
- EDGE-3: Missing/extra container, duplicate or unknown type
  - Expected: Hold complete sum.
- EDGE-4: Known key admin missing, partial, blank
  - Expected: Known denominator retained; partial separate; blank ignored.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
