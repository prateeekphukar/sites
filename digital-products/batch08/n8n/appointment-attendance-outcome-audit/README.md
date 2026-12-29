# Appointment attendance outcome audit

**Category:** Service operations • **Manual only** • **Synthetic starter**

Audit recorded attendance outcomes for past scheduled booking intervals, distinct IDs and completed actual minutes. Report no-show percentage using only valid completed/no-show records, keep cancelled and held records separate.

![Workflow diagram](diagram.svg)

## Setup
1. Open a private test n8n instance, create a blank workflow and import `workflow.json` through the editor. Confirm Manual Trigger → Synthetic fixture (Code v2) → Audit recorded attendance (Code v2).
2. Keep inactive. Inspect both Code nodes and run manually on fixtures. Review the terminal node JSON. No credentials, destinations, external trigger or account action.
3. Fallback: if import fails, recreate those three nodes, set both Code nodes to JavaScript / Run Once for All Items, copy the respective `jsCode` strings from JSON into their editors, and connect left to right.
4. Execution input/output may be retained. Start with synthetic pseudonymous IDs; consider real data only in an authorized private instance with appropriate retention and access controls.

## Configuration
Set `asOf`, and unique `bookingId`, scheduled start/end, outcome completed/no_show/cancelled. Completed rows need actualStart/actualEnd; no-show/cancelled must not include actual times. Use minute timestamps YYYY-MM-DDTHH:MMZ or explicit numeric offset ±HH:MM, converted internally to UTC. No strings lacking timezone offsets.

## Expected fixture result
2 completed (50 + 70 = 120 actual minutes), 1 no-show, 1 cancellation, 1 future record held. No-show denominator 3; 33.33%; average completed 60 minutes. No inferred revenue.

## Limits
Recorded statuses are supplied, not verified attendance. Missing actual times hold the completed row, so denominator is validated subset only. Out-of-schedule actual durations are allowed and reported. No customer ranking, payment, attendance inference or revenue estimate.

## Verification
Offline Node VM checked JSON node and connection shape, types/versions, data envelopes and exact embedded fixture and logic including negative cases. Actual n8n import/runtime **not verified** (n8n executable not available). Original workflow logic and diagram.

[Workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
