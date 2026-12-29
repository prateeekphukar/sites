# Shared home essentials assignment review

**Category:** Household setup • **Manual only** • **Synthetic starter**

Review shared essentials against recorded quantity targets and purchase commitments. Identify duplicate commitments, missing owners and quantity mismatch; exclude personal-only entries.

![Workflow diagram](diagram.svg)

## Setup
1. In a private test n8n instance, create a blank workflow and import `workflow.json` from the editor. Confirm Manual Trigger → Synthetic fixture (Code v2) → Review (Code v2).
2. Keep inactive and run on supplied synthetic fixture first. Inspect the terminal node JSON before adapting. No credentials, destinations, external trigger or external action.
3. If import fails, recreate the three nodes: Manual Trigger and two Code nodes in JavaScript / Run Once for All Items mode. Copy the respective `jsCode` strings out of workflow.json and connect left to right. Verify exact fixture result.
4. Executions may retain inputs/outputs. Use only synthetic IDs for learning, and only use real records in an authorized private instance with suitable retention/access controls. Never publish real evidence or personal details.

## Configuration
Rows have itemId, scope shared/personal and positive integer targetQty. Commitments have commitmentId unique, itemId, ownerAlias, positive integer units and status committed/purchased/cancelled. One record represents the latest commitment state; update existing status rather than adding another row as a state change. Multiple valid active commitments deliberately route to manual review, even if the total equals target.

## Expected fixture result
K1 matches, K2 has two active commitments and over-target units 2 vs 1, K3 unassigned, K4 personal excluded, K5 quantity mismatch 1 vs 3. No purchase or payment.

## Limits
No shopping or financial action. Split buying may be intentional; multiple commitments indicate review, not proof of duplicate purchases. Owner aliases required for shared commitments.

## Verification
Offline Node VM tests validate exact embedded fixtures and logic, JSON topology, node versions and negative examples. Actual n8n import/runtime **not verified**; instance not used. Original workflow logic, synthetic records and diagram.

[Workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
