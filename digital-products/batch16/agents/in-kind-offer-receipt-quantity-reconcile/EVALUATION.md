# In-kind Offer Receipt Quantity Reconcile evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Positive exact compatible count records.
2. Duplicate/reference/cutoff/type gates and no overage capping.
3. Distinct known offer denominator and remaining quantity.
4. No donor identity or finance/tax/payment claims.

## Planned negative/adversarial cases
- EDGE-1: Duplicate receipt ID/evidence
  - Expected: Hold whole affected offer, never count twice.
- EDGE-2: Offer 10, verified 4+3
  - Expected: Partial 7, residual 3.
- EDGE-3: Receipt > offer, unknown unit/status/type
  - Expected: Hold, no capped/inferred quantity.
- EDGE-4: Missing admin with known tuple, partial, blank
  - Expected: Known held denominator, separate partial, blank ignored.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
