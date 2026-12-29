# Assignment deadline capacity check

**Category:** Student planning • **Manual only** • **Synthetic starter**

Compare remaining assignment effort with pre-deadline usable minutes, grouping all work due at the same deadline and counting shared capacity only once. Exclude every overlapping or invalid slot conservatively.

![Workflow diagram](diagram.svg)

## Setup
1. In a private test n8n instance, create a blank workflow and import the supplied `workflow.json` through the editor's workflow menu. Confirm Manual Trigger → Synthetic fixture (Code v2) → Compare effort and capacity (Code v2).
2. Keep inactive and inspect both Code nodes. Execute manually and review the final node's JSON. No credentials, destinations, automatic triggers or actual account changes.
3. Fallback if import is rejected: recreate those three built-in nodes, set both Code nodes to JavaScript / Run Once for All Items, copy their respective `jsCode` values from the JSON, and connect them left to right. Run with synthetic input.
4. Input and execution output may be retained in n8n. Use authorized private data only after evaluating retention, permissions and safe testing.

## Configuration
Specify `asOf` and slot start/end plus assignment due timestamps in UTC YYYY-MM-DDTHH:MMZ (convert local times first). Up to 500 distinct slot IDs and up to 10,000 distinct assignment IDs; remainingMinutes 0–1,000,000. Slots touching endpoints are nonoverlapping. Each capacity window is clipped to asOf and deadline. Cumulative demand includes all valid earlier/same deadline tasks.

## Expected fixture result
S1/S2 both overlap and are excluded. First deadline 150 effort vs 120 usable minutes → 30-minute shortfall. Second deadline cumulative 210 vs 240 usable → 30 minutes slack. Capacity counts only supplied valid slots.

## Limits and safeguards
Planning estimates only: no reminders, timer, homework, schedule edits, submission actions or time-zone conversion. Capacity assumes work can be split over any usable slots and effort estimates are correct; buffers, breaks, feasibility by task and due-date exceptions require review.

## Verification
Offline Node VM tests verify imported-format JSON structure, node versions, connections, exact embedded fixtures and business code outputs plus negative cases. Actual n8n import/runtime is **not verified**: no n8n executable or instance was available. Original logic and diagram.

[Import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data envelope](https://docs.n8n.io/data/data-structure/)
