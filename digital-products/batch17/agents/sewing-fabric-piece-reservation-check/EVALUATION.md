# Sewing Fabric Piece Reservation Check evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact positive integer dimensions and unit.
2. Distinct length sum, independent width gate.
3. Known piece denominator and conflicts.
4. No cutting/layout/fit claim.

## Planned negative/adversarial cases
- EDGE-1: Width over while length under
  - Expected: Hold width, null residual.
- EDGE-2: Total length exceeds available
  - Expected: Hold length, never cap.
- EDGE-3: Duplicate reservations or wrong unit
  - Expected: Hold piece aggregate.
- EDGE-4: Missing admin, partial, blank, unknown type
  - Expected: Known piece held, separate partial, ignore blank, unknown held.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
