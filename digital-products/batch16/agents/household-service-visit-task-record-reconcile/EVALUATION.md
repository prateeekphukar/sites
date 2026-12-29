# Household Service Visit Task Record Reconcile evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Explicit visit/task/item/version/date checks.
2. No duplicate or unknown completion counted.
3. Correct distinct requirement denominator and partials.
4. No technical repair or actual completion claim.

## Planned negative/adversarial cases
- EDGE-1: Repeated observation completed and incomplete
  - Expected: Hold duplicate.
- EDGE-2: Known baseline missing admin
  - Expected: Retain held in denominator.
- EDGE-3: Future/date-less/wrong visit
  - Expected: Hold; no completion.
- EDGE-4: Unidentified or blank record and unknown type
  - Expected: Partial separate, blank ignored, unknown held.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
