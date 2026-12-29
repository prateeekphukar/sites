# Utility Bill Period Coverage Audit evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact service/unit/version/bounds and half-open arithmetic.
2. All gaps/overlaps, no double-counted days.
3. Held/partial/blank and unknown type handled.
4. No inferred consumption, payment or financial advice.

## Planned negative/adversarial cases
- EDGE-1: Adjacent [1,5),[5,11)
  - Expected: No overlap.
- EDGE-2: Nested and triple overlaps
  - Expected: Union coverage and overlap count days once.
- EDGE-3: Unknown bill type or duplicate/reversed/outside interval
  - Expected: Hold affected cycle; no clipping.
- EDGE-4: Missing admin, unknown partial, blank
  - Expected: Known cycle held, separate partial, ignore blank.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
