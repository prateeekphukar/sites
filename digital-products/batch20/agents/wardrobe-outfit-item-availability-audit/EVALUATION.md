# Wardrobe Outfit Item Availability Audit evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact outfit/item/version and date.
2. Explicit record availability states and duplicates.
3. Known denominator plus optional/unlinked.
4. No body sizes/photos/styling/shopping.

## Planned negative/adversarial cases
- EDGE-1: Laundry/repair/unavailable explicit
  - Expected: Assessed as not available, not unknown.
- EDGE-2: Unknown state/type or missing observation
  - Expected: Hold, never assume available.
- EDGE-3: Stale/wrong revision or duplicates
  - Expected: Hold.
- EDGE-4: Known missing admin vs partial/blank/optional
  - Expected: Known held, partial separate, blank ignored; optional separate.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
