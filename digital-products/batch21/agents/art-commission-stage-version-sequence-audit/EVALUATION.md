# Art Commission Stage Version Sequence Audit evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact stage/version/order and offset timestamps.
2. Required predecessor chain strictly before.
3. Known required denominator, optional/unlinked.
4. No actual art quality, approval, rights or communication.

## Planned negative/adversarial cases
- EDGE-1: Later accepted earlier/equal time
  - Expected: Hold later accepted, predecessor stays recorded.
- EDGE-2: Earlier required stage missing or rework
  - Expected: Later accepted held.
- EDGE-3: Duplicate/conflicting/wrong version/unknown type
  - Expected: Hold, no latest choice.
- EDGE-4: Missing admin, partial, blank, optional
  - Expected: Known denominator retained, partial separate, blank ignored; optional separate.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
