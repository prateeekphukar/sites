# Catalog Channel Variant Key Crosswalk evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact versioned master and channel/market key.
2. Unique external tuple and stale/duplicate checks.
3. Known denominator and unlinked distinction.
4. No real data or account/publication action.

## Planned negative/adversarial cases
- EDGE-1: Two master variants claim same external key
  - Expected: Hold both, not first-wins.
- EDGE-2: Same listing distinct external variants
  - Expected: Valid when independent exact evidence.
- EDGE-3: Stale or wrong version, unknown type
  - Expected: Hold, no scraping.
- EDGE-4: Known missing admin vs partial/blank
  - Expected: Known denominator held; partial separate; blank ignored.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
