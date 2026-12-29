# Newsletter Issue Block Order Evidence evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact issue/version/role/ordinal.
2. Duplicate ordinals and evidence held.
3. Required denominator and optional/excluded separate.
4. No body/address, sending, spam or tracking.

## Planned negative/adversarial cases
- EDGE-1: Observed two blocks same ordinal
  - Expected: Hold affected required keys.
- EDGE-2: Wrong role/version or unknown type
  - Expected: Hold, no inferred layout.
- EDGE-3: Optional/excluded vs required
  - Expected: Separate; not denominator.
- EDGE-4: Missing admin/partial/blank
  - Expected: Known required held once, partial separate, blank ignored.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
