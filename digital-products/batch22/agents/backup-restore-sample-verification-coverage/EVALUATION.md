# Backup Restore Sample Verification Coverage evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact sample/run/snapshot key and evidence.
2. Zero byte and abstract label compare; not retrieved distinct.
3. Known denominator and unlinked/duplicate holds.
4. No actual restore, hash, files or security claim.

## Planned negative/adversarial cases
- EDGE-1: Expected and retrieved zero bytes
  - Expected: Valid exact match if abstract labels equal.
- EDGE-2: Different label or byte count
  - Expected: Recorded field difference.
- EDGE-3: Explicit not retrieved vs missing
  - Expected: Separate assessed state vs missing held.
- EDGE-4: Duplicate/stale/unknown/admin/partial/blank
  - Expected: Known held, partial separate, blank ignored; never scan files.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
