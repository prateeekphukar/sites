# SOP evidence gap checklist

**Category:** Training • **Manual only** • **Synthetic starter**

Cross-check explicit pseudonymous worker identifiers and required SOP competencies against supplied evidence records. Flag missing, pending, expired and duplicate records for human follow-up.

![Workflow diagram](diagram.svg)

## Setup
1. In your own test n8n instance, create a blank workflow and select Import JSON in the workflow menu. Load the supplied `workflow.json`; confirm three nodes: Manual Trigger → Synthetic fixture (Code v2) → Check evidence matrix (Code v2).
2. Keep inactive. Inspect each Code node and run manually (Execute Workflow). Review the final node JSON. No credentials, destinations or automatic triggers.
3. If import is rejected, create those three nodes manually, set both Code nodes to JavaScript / Run Once for All Items, and paste the matching `jsCode` fields from the JSON into their editors. Connect left to right.
4. Execution inputs/outputs may be retained by n8n. Use synthetic fixtures first; only authorized data in a properly configured private instance. Never enable automatic or real account actions from this starter.

## Configuration
Set `asOf` (YYYY-MM-DD), `people` and `competencies` to unique case-sensitive identifiers, 1–100 each. Each row has `person`, `competency`, `status` pending/verified, `reference` non-empty when verified, and `validThrough` ISO date inclusive. Verified means user-marked evidence status, not proof this workflow inspected documents.

## Expected result
Four pairs checked: WORKER-A/SOP-01 complete evidence record; A/SOP-02 not verified; B/SOP-01 expired; B/SOP-02 missing. One complete, three gaps, no certification issued.

## Limits
No worker performance rating or access enforcement; no training certification, legal compliance, document reading, employee monitoring, personal dossiers, or external notification. The output omits original reference text, but n8n retains node inputs according to its settings.

## Verification
The node type/version, JSON workflow shape, graph connections, data envelopes, and exact code with synthetic edge cases were tested in an offline Node VM harness. Actual n8n import/runtime **not verified** (n8n unavailable). No live services used. Original logic and diagram.

[Import/export guide](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [n8n data structure](https://docs.n8n.io/data/data-structure/)
