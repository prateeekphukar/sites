# Versioned dependency change impact review

**Category:** Client delivery • **Manual only** • **Synthetic starter**

Validate a versioned directional dependency graph and list possible direct/transitive downstream impacts from each proposed node change. Reject unknown/duplicate edges and fail closed if any cycle prevents reliable topological validation.

![Workflow diagram](diagram.svg)

## Setup
1. In your own test n8n instance, create a blank workflow and select Import JSON in the workflow menu. Import `workflow.json`, inspect the three nodes: Manual Trigger → Synthetic fixture (Code v2) → Validate graph and impact (Code v2).
2. Leave inactive. Click Execute Workflow manually. Inspect the last node JSON. No credentials, automatic triggers, outside destinations or actual actions.
3. If import fails, create the same three built-in nodes, select JavaScript / Run Once for All Items in both Code nodes, and paste the respective `jsCode` fields from the JSON. Connect left to right and execute manually.
4. Use synthetic test input first. n8n may retain node inputs and outputs in its execution history; use authorized data only in a private instance with suitable retention and access controls.

## Configuration
Supply graphVersion, distinct `nodes` IDs (1–1000), ≤5000 `edges` with from/to meaning 'from may affect to', and proposed rows with unique changeId, nodeId and graphVersion. Direction matters. A cycle produces no change results and lists unresolved nodes (may include cycle descendants, not proven cycle members).

## Expected result
C1 direct B/C and transitive B/C/D; C2 B affects D; C3 isolated E no downstream; stale C4 and unknown-node C5 held. Changes applied zero.

## Limits and safeguards
Possible impact reachability, not effect magnitude or dependency verification. Missing edges produce incomplete analysis. No project execution, release, schedule change or actual task creation.

## Verification
Offline test harness verified workflow JSON shape, connections, built-in types and versions, output item envelope and exact embedded fixture plus logic, including edge cases. Actual n8n import/runtime is **not verified**; no local n8n executable or instance was available. Original code and diagram; official n8n documentation only for compatibility.

[Import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data envelopes](https://docs.n8n.io/data/data-structure/)
