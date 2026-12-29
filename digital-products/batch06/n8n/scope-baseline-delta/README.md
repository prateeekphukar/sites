# Versioned scope baseline delta review

**Category:** Client delivery • **Manual only** • **Synthetic starter**

Review one immutable declared baseline snapshot against draft add/modify/remove proposals. Check expected version, targets, unique IDs and competing changes to the same target. Compute hours delta only for valid independent drafts, never modify or approve the snapshot.

![Workflow diagram](diagram.svg)

## Setup
1. In your own test n8n instance, create a blank workflow and select Import JSON in the workflow menu. Import `workflow.json`, inspect the three nodes: Manual Trigger → Synthetic fixture (Code v2) → Review proposed changes (Code v2).
2. Leave inactive. Click Execute Workflow manually. Inspect the last node JSON. No credentials, automatic triggers, outside destinations or actual actions.
3. If import fails, create the same three built-in nodes, select JavaScript / Run Once for All Items in both Code nodes, and paste the respective `jsCode` fields from the JSON. Connect left to right and execute manually.
4. Use synthetic test input first. n8n may retain node inputs and outputs in its execution history; use authorized data only in a private instance with suitable retention and access controls.

## Configuration
Supply `baseline.version`, and `baseline.items` with unique itemId, whole nonnegative hours, description and criteria. Rows require changeId, baseVersion, itemId, operation (add/modify/remove); add/modify need proposed hours/description/criteria. Each target may have one draft per batch; multiple proposals are held to resolve in context.

## Expected result
Baseline stays 6 hours. C1 ready for review with +2 hours, C3 +3; C2 stale baseline and C4 unknown target held. Applied/approved counts remain zero.

## Limits and safeguards
Baseline approval is supplied, not verified; no legal interpretation, quote, approval, agreement, payment or actual scope change. Do not treat total estimate or draft as binding; contradictory target proposals must be resolved by human review.

## Verification
Offline test harness verified workflow JSON shape, connections, built-in types and versions, output item envelope and exact embedded fixture plus logic, including edge cases. Actual n8n import/runtime is **not verified**; no local n8n executable or instance was available. Original code and diagram; official n8n documentation only for compatibility.

[Import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data envelopes](https://docs.n8n.io/data/data-structure/)
