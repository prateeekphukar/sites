# Tabletop Play Session Record Reconcile evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Explicitly non-gambling and synthetic scope.
2. Exact participant evidence, date, duration, completion.
3. Known denominator and explicit absence vs unknown.
4. No real names, rules, betting, stakes, payout or rankings.

## Planned negative/adversarial cases
- EDGE-1: Zero explicit duration vs absent
  - Expected: Zero supported, missing held.
- EDGE-2: Wrong edition/date or duplicate participant
  - Expected: Hold, not selected newest.
- EDGE-3: Explicit not_participated
  - Expected: Comparable but not numerator.
- EDGE-4: Unknown type/admin/partial/blank or gambling
  - Expected: Held distinctions; gambling blocked.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
