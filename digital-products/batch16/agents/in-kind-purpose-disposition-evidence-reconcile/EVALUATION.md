# In-kind Purpose Disposition Evidence Reconcile evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact purpose/lot/unit/destination and cutoff.
2. Only explicit confirmed receipt counted.
3. Conservation with overdraw and unresolved holds.
4. No donor/beneficiary, tax or action claims.

## Planned negative/adversarial cases
- EDGE-1: Sent/assigned only
  - Expected: No receipt counted; explicit outstanding remains.
- EDGE-2: Confirmed wrong destination or purpose
  - Expected: Hold scope, no legal inference.
- EDGE-3: Overdraw or duplicate event
  - Expected: Hold aggregate, do not cap or double-count.
- EDGE-4: Known missing admin, partial, blank, unknown type
  - Expected: Retain denominator held, partial separate, ignore blank; unknown held.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
