# Gear return inspection record clearance

**Category:** Community gear pooling • **Manual only** • **Synthetic starter**

Reconcile checked-out component quantities against unique return evidence and explicit ready-for-reuse inspection records. Unknown, missing/damaged components and stale or duplicated inspection hold.

![Workflow diagram](diagram.svg)

## Setup
1. In a private test n8n instance, create a blank workflow and import `workflow.json` from the editor. Confirm Manual Trigger → Synthetic fixture (Code v2) → Review (Code v2).
2. Keep inactive and run on supplied synthetic fixture first. Inspect the terminal node JSON before adapting. No credentials, destinations, external trigger or external action.
3. If import fails, recreate the three nodes: Manual Trigger and two Code nodes in JavaScript / Run Once for All Items mode. Copy the respective `jsCode` strings out of workflow.json and connect left to right. Verify exact fixture result.
4. Executions may retain inputs/outputs. Use only synthetic IDs for learning, and only use real records in an authorized private instance with suitable retention/access controls. Never publish real evidence or personal details.

## Configuration
Rows contain unique loanId + componentId and positive outUnits. Returns contain globally unique returnId, loanId, componentId, units, condition intact/damaged/unknown and returnedAt. Inspections contain unique inspectionRef, loanId, componentId, inspectedUnits, decision ready or other and inspectedAt. Explicit minute timestamps with Z/offset; asOf is snapshot. For each component use one current inspection explicitly spanning all expected units after the last return.

## Expected fixture result
L1 BODY record complete; CABLE quantity short, hold L1. L2 damage hold despite ready inspection. L3 missing inspection hold. L4 inspection predates return, hold. No loan has complete evidence.

## Limits
Record gate only; never declares equipment safe or physically available. Missing checkout, partial returns, duplicate IDs, unknown condition and inspection not supported by returned quantity hold. Never update inventory or alter a loan.

## Verification
Offline Node VM tests validate exact embedded fixtures and logic, JSON topology, node versions and negative examples. Actual n8n import/runtime **not verified**; instance not used. Original workflow logic, synthetic records and diagram.

[Workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
