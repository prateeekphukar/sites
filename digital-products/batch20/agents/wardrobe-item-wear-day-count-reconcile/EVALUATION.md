# Wardrobe Item Wear Day Count Reconcile evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact scope dates and explicit completeness.
2. One day per item, duplicates held, zero distinct.
3. Opening+days−closing arithmetic only complete.
4. No real people, styling, shopping or financial advice.

## Planned negative/adversarial cases
- EDGE-1: Two unique days + opening 10
  - Expected: Calculated closing 12.
- EDGE-2: No events with affirmative completeness vs false
  - Expected: Explicit complete gives zero; false/null held.
- EDGE-3: Repeated day, duplicate ref, stale/wrong scope/unknown type
  - Expected: Hold aggregate.
- EDGE-4: Missing admin/partial/blank
  - Expected: Known held denominator, partial separate, blank ignored.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
