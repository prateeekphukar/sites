# Version and authority feedback conflict review

**Category:** Client delivery • **Manual only** • **Synthetic starter**

Group feedback by deliverable against the declared current version and supplied authority ordering. Flag same-rank contradictions, surface lower-ranked dissent, and provide candidates only for human review.

![Workflow diagram](diagram.svg)

## Setup
1. In your own test n8n instance, create a blank workflow and select Import JSON in the workflow menu. Import `workflow.json`, inspect the three nodes: Manual Trigger → Synthetic fixture (Code v2) → Review feedback conflicts (Code v2).
2. Leave inactive. Click Execute Workflow manually. Inspect the last node JSON. No credentials, automatic triggers, outside destinations or actual actions.
3. If import fails, create the same three built-in nodes, select JavaScript / Run Once for All Items in both Code nodes, and paste the respective `jsCode` fields from the JSON. Connect left to right and execute manually.
4. Use synthetic test input first. n8n may retain node inputs and outputs in its execution history; use authorized data only in a private instance with suitable retention and access controls.

## Configuration
Supply `version` and unique ordered `authorityOrder` role labels highest to lowest. Feedback rows have unique feedbackId, itemId, version, role from the list, and choice keep/change/remove. Unknown roles or stale version are held; no actual role verification.

## Expected result
D1 candidate keep (owner) with observer dissent; D2 equal-ranked change/remove conflict held; F5 stale version held; D4 consistent candidate change ready for owner review. No decisions applied.

## Limits and safeguards
Role rankings are declared by the user and not authenticated. Contradictory feedback requires discussion; neither precedence nor agreement establishes legal approval. No communications, replies, version change or deliverable modifications.

## Verification
Offline test harness verified workflow JSON shape, connections, built-in types and versions, output item envelope and exact embedded fixture plus logic, including edge cases. Actual n8n import/runtime is **not verified**; no local n8n executable or instance was available. Original code and diagram; official n8n documentation only for compatibility.

[Import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data envelopes](https://docs.n8n.io/data/data-structure/)
