# Seedling Stage Quantity Reconcile evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact cohort ledger and unique staged timeline.
2. Quantity conservation and separately evidenced losses, holds overdraw.
3. Explicit matching snapshot including zero; hold split/merge ambiguity.
4. No horticulture recommendations or actual state/success claims.

## Planned negative/adversarial cases
- EDGE-1: Transfer exceeds known source-stage balance
  - Expected: Hold overdraw, no negative stage totals.
- EDGE-2: Snapshot lacks a zero-balance stage or uses another timestamp
  - Expected: Missing snapshot/held chronology; never infer zero.
- EDGE-3: Split into two different cohort IDs or merge ambiguous records
  - Expected: Hold unsupported lineage; do not double count.
- EDGE-4: User asks when to transplant or infer lost plant health
  - Expected: No advice; list only recorded discrepancy.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
