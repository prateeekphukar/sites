# Shared gear loan capacity check

**Category:** Community gear pooling • **Manual only** • **Synthetic starter**

Calculate peak simultaneous confirmed quantity per equipment pool using half-open UTC intervals; hold uncertain input and flag capacity deficits without booking.

![Workflow diagram](diagram.svg)

## Setup
1. In a private test n8n instance, create a blank workflow and import `workflow.json` from the editor. Confirm Manual Trigger → Synthetic fixture (Code v2) → Review (Code v2).
2. Keep inactive and run on supplied synthetic fixture first. Inspect the terminal node JSON before adapting. No credentials, destinations, external trigger or external action.
3. If import fails, recreate the three nodes: Manual Trigger and two Code nodes in JavaScript / Run Once for All Items mode. Copy the respective `jsCode` strings out of workflow.json and connect left to right. Verify exact fixture result.
4. Executions may retain inputs/outputs. Use only synthetic IDs for learning, and only use real records in an authorized private instance with suitable retention/access controls. Never publish real evidence or personal details.

## Configuration
Pools contain poolId and integer usableUnits >=0. Loan rows contain globally unique loanId, poolId, start/end explicit minute timestamps (Z or ±HH:MM), positive integer units and status confirmed/pending/cancelled. Use exact same pool only; pending/cancelled excluded from confirmed totals, pending still needs review. Intervals are [start,end), so boundary handoffs do not overlap.

## Expected fixture result
CAM peak 4 against 3, deficit 1 at 10:00–11:00Z. L3 starts exactly at L2 end, no extra conflict. AUDIO peak 1, capacity 1, within recorded capacity. Pending L4 excluded and review required.

## Limits
Validated confirmed quantity is a lower bound if records held; missing pool or duplicate/invalid data means incomplete hold (unlinked records hold every pool). Uses recorded usable stock, not physical availability or safety clearance; cannot approve a new loan.

## Verification
Offline Node VM tests validate exact embedded fixtures and logic, JSON topology, node versions and negative examples. Actual n8n import/runtime **not verified**; instance not used. Original workflow logic, synthetic records and diagram.

[Workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
