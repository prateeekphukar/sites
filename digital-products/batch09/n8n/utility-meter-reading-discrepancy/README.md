# Utility meter reading discrepancy review

**Category:** Household records • **Manual only** • **Synthetic starter**

Compare reported usage with the difference between independently entered actual boundary readings for the same meter, unit and exact period; hold uncertainty.

![Workflow diagram](diagram.svg)

## Setup
1. In a private test n8n instance, create a blank workflow and import `workflow.json` from the editor. Confirm Manual Trigger → Synthetic fixture (Code v2) → Review (Code v2).
2. Keep inactive and run on supplied synthetic fixture first. Inspect the terminal node JSON before adapting. No credentials, destinations, external trigger or external action.
3. If import fails, recreate the three nodes: Manual Trigger and two Code nodes in JavaScript / Run Once for All Items mode. Copy the respective `jsCode` strings out of workflow.json and connect left to right. Verify exact fixture result.
4. Executions may retain inputs/outputs. Use only synthetic IDs for learning, and only use real records in an authorized private instance with suitable retention/access controls. Never publish real evidence or personal details.

## Configuration
Rows contain unique periodId, meterId, unit, exact start/end explicit minute timestamps, nonnegative reportedUsage. Readings contain unique readingId, meterId, unit, recordedAt, nonnegative value and kind actual/estimated. Tolerances list one unit and nonnegative tolerance each. Matching uses normalized UTC minute, exact case-sensitive units. Delta is observed minus reported; no cross-unit totals. Floating-point comparison uses a small numerical epsilon for exact boundary.

## Expected fixture result
M1 observed 100 vs 90, discrepancy +10. M2 observed 12.4 vs 12, within 0.5. M3 negative change held, M4 estimated boundary held. No bill/tariff determined.

## Limits
Readings are supplied, not verified; same meter and unit only. No inferred reset/rollover, estimated reading, bill, rate, legal dispute or payment. Numeric results may show floating-point representation.

## Verification
Offline Node VM tests validate exact embedded fixtures and logic, JSON topology, node versions and negative examples. Actual n8n import/runtime **not verified**; instance not used. Original workflow logic, synthetic records and diagram.

[Workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
