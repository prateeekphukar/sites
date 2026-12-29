# Backup Snapshot Window Evidence Audit evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact policy/window and half-open offset bounds.
2. Unique observation and explicit status.
3. Required denominator and optional/unlinked.
4. No actual backup, system access, security/compliance assurance.

## Planned negative/adversarial cases
- EDGE-1: End timestamp equals window end
  - Expected: Outside half-open bounds; held.
- EDGE-2: Explicit failed/not run vs missing
  - Expected: Assessed status vs absent held.
- EDGE-3: Overlap/duplicate snapshot ref/stale/unknown type
  - Expected: Hold affected keys.
- EDGE-4: Missing admin/partial/blank/optional
  - Expected: Known held denominator, partial separate, blank ignored; optional separate.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
