# Catalog Channel Price Snapshot Reconcile evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact currency/basis/version/time.
2. Signed difference and explicit zero.
3. Known denominator, duplicate/unlinked holds.
4. No actual pricing advice or account action.

## Planned negative/adversarial cases
- EDGE-1: Explicit zero vs null
  - Expected: Zero comparable when fully evidenced; null held.
- EDGE-2: Price type/currency mismatch
  - Expected: Hold; no conversion or discounts.
- EDGE-3: Duplicate, stale/future/unknown snapshot
  - Expected: Hold.
- EDGE-4: Missing admin/partial/blank
  - Expected: Known held denominator, partial separate, blank ignored.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
