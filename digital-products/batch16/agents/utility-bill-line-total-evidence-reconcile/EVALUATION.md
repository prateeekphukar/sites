# Utility Bill Line Total Evidence Reconcile evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact same currency/version and complete set.
2. Signed integer sum, zero vs missing, null held difference.
3. Known required key/admin vs partial/blank and duplicate rules.
4. No financial/tax/payment or real account data.

## Planned negative/adversarial cases
- EDGE-1: Explicit zero vs missing amount
  - Expected: Zero verified; missing held.
- EDGE-2: Signed credit and exact currency
  - Expected: Integer sum; no FX.
- EDGE-3: Duplicate, extra or unknown component type
  - Expected: Hold whole statement; difference null.
- EDGE-4: Known required key missing admin; partial; blank
  - Expected: Known denominator held, partial separate, blank ignore.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
