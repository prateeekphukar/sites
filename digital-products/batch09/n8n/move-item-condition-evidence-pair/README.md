# Move item condition evidence pairing

**Category:** Household move • **Manual only** • **Synthetic starter**

Pair dated pre-move and post-move evidence for each item. Report changed recorded condition and incomplete/ambiguous pairs without deciding responsibility.

![Workflow diagram](diagram.svg)

## Setup
1. In a private test n8n instance, create a blank workflow and import `workflow.json` from the editor. Confirm Manual Trigger → Synthetic fixture (Code v2) → Review (Code v2).
2. Keep inactive and run on supplied synthetic fixture first. Inspect the terminal node JSON before adapting. No credentials, destinations, external trigger or external action.
3. If import fails, recreate the three nodes: Manual Trigger and two Code nodes in JavaScript / Run Once for All Items mode. Copy the respective `jsCode` strings out of workflow.json and connect left to right. Verify exact fixture result.
4. Executions may retain inputs/outputs. Use only synthetic IDs for learning, and only use real records in an authorized private instance with suitable retention/access controls. Never publish real evidence or personal details.

## Configuration
Each row has itemId, phase before/after, condition intact/marked/broken/missing_component, evidenceRef (unique opaque alias), recordedAt; set asOf. Timestamp format YYYY-MM-DDTHH:MMZ or explicit ±HH:MM. No photo links or image uploads. Store actual evidence privately.

## Expected fixture result
I1 unchanged, I2 recorded changed condition, I3 missing after held, I4 reverse chronology held; 2 of 4 paired, coverage 50%, 1 change.

## Limits
Does not examine photos. A pair is record completeness, not proof of condition or liability. Unknown phase, unknown condition, repeated references and non-increasing chronology held. Coverage denominator known represented item IDs only; unlinked rows separate.

## Verification
Offline Node VM tests validate exact embedded fixtures and logic, JSON topology, node versions and negative examples. Actual n8n import/runtime **not verified**; instance not used. Original workflow logic, synthetic records and diagram.

[Workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
