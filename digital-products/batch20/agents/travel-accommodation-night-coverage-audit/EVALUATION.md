# Travel Accommodation Night Coverage Audit evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact local date-night window and confirmed state.
2. Union/gap/overlap arithmetic and zero distinction.
3. Known denominator/held/unlinked.
4. No actual trip booking, guest or travel advice.

## Planned negative/adversarial cases
- EDGE-1: Adjacent valid booked periods
  - Expected: No overlap.
- EDGE-2: Nested/triple intervals
  - Expected: Union and overlap each date-night once.
- EDGE-3: Outside/reversed/duplicate/nonconfirmed
  - Expected: Hold scope; no clipping.
- EDGE-4: Explicit zero-night and missing admin/partial/blank
  - Expected: Zero only allowed explicitly; known held/partial separate/blank ignored.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
