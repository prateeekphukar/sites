# Stale task review queue

**Category:** Productivity • **Local/synthetic starter** • **Manual only**

Select open and blocked tasks with last update at least a configurable number of calendar days ago. Sort by priority, then aging, then ID. Keeps done and fresh counts separate.

![Workflow diagram](diagram.svg)

## Setup

1. Open your own compatible n8n instance and create a blank workflow. Import the included `workflow.json` from the workflow menu (UI label varies by n8n version).
2. Confirm exactly three built-in nodes appear: Manual Trigger → Synthetic fixture (Code v2, JavaScript) → Prioritize stale work (Code v2, JavaScript).
3. Keep this flow inactive; click Execute Workflow to run the fixture after inspecting both Code nodes. Open the terminal Code node's JSON output. There are no credentials or destinations.
4. If the runtime rejects the import, create those three nodes manually in that order, set both Code nodes to Run Once for All Items, and copy the corresponding `jsCode` fields from the JSON. Re-run only on your own test instance.
5. n8n can retain workflow inputs and outputs in execution history. Keep synthetic fixtures or configure appropriate retention and permissions before introducing any authorized real data. Do not import into production automatically.

## Configuration

Edit `asOf` to an explicit YYYY-MM-DD; set `thresholdDays` to an integer from 1 to 365. Rows need distinct `id`, `status` (open, blocked, done), `updated` date, and `priority` (high, medium, low). Dates use UTC calendar days; do not interpret the as-of fixture as the current date.

## Expected default output

T2 (high, 7 idle days) sorts before T1 (medium, 14 idle days). One fresh task, one done, and the future update T5 is held.

## Limitations

No task-system connection, alerts or status updates. It is a review queue keyed to explicit snapshots, not a scheduled notification or live task monitor.

## Verification

The JSON structure, node IDs, types, versions, connection endpoints, and JavaScript output envelope were checked. The fixture and exact embedded business logic were executed under an offline Node.js VM harness, including invalid-input cases. n8n itself was not installed in the available environment: import and live n8n execution are **not verified**. No production data or accounts accessed. Original workflow logic; official n8n guidance was used only for compatibility.

[Workflow import and export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
