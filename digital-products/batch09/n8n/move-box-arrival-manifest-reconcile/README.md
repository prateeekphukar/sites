# Move box arrival manifest reconciliation

**Category:** Household move • **Manual only** • **Synthetic starter**

Compare the recorded dispatch manifest against actual arrival records by box ID and destination room. Flag missing, unexpected, wrong-room and duplicate evidence rather than treating packing as arrival.

![Workflow diagram](diagram.svg)

## Setup
1. In a private test n8n instance, create a blank workflow and import `workflow.json` from the editor. Confirm Manual Trigger → Synthetic fixture (Code v2) → Review (Code v2).
2. Keep inactive and run on supplied synthetic fixture first. Inspect the terminal node JSON before adapting. No credentials, destinations, external trigger or external action.
3. If import fails, recreate the three nodes: Manual Trigger and two Code nodes in JavaScript / Run Once for All Items mode. Copy the respective `jsCode` strings out of workflow.json and connect left to right. Verify exact fixture result.
4. Executions may retain inputs/outputs. Use only synthetic IDs for learning, and only use real records in an authorized private instance with suitable retention/access controls. Never publish real evidence or personal details.

## Configuration
Set rows to dispatched boxes only (boxId, destinationRoom, dispatchRef); arrivals contains independently recorded boxId, arrivalRoom, arrivalRef. IDs and room labels must be exact, nonblank, trimmed strings, max 80 chars. Separate unique dispatch and arrival references. Use aliases and never embed real addresses.

## Expected fixture result
BX1 matched, BX2 wrong room, BX3 has no arrival record, BX4 held for duplicate arrival, BX9 unexpected; totals are 1 each, review required. Missing record is not proof of loss.

## Limits
No scanning or physical tracking. Unknown rows with missing ID block overall review even if other pairs match. No insurance or liability conclusions.

## Verification
Offline Node VM tests validate exact embedded fixtures and logic, JSON topology, node versions and negative examples. Actual n8n import/runtime **not verified**; instance not used. Original workflow logic, synthetic records and diagram.

[Workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
