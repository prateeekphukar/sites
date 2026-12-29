# Appointment setup and cleanup conflict check

**Category:** Scheduling • **Manual only** • **Synthetic starter**

Convert timezone-offset minute intervals into UTC; add supplied setup and cleanup buffers; identify overlaps when active records share provider/resource. Ignore cancelled supplied records, hold invalid, and do not treat touching endpoints as conflicts.

![Workflow diagram](diagram.svg)

## Setup
1. Open a private test n8n instance, create a blank workflow and import `workflow.json` through the editor. Confirm Manual Trigger → Synthetic fixture (Code v2) → Review buffered intervals (Code v2).
2. Keep inactive. Inspect both Code nodes and run manually on fixtures. Review the terminal node JSON. No credentials, destinations, external trigger or account action.
3. Fallback: if import fails, recreate those three nodes, set both Code nodes to JavaScript / Run Once for All Items, copy the respective `jsCode` strings from JSON into their editors, and connect left to right.
4. Execution input/output may be retained. Start with synthetic pseudonymous IDs; consider real data only in an authorized private instance with appropriate retention and access controls.

## Configuration
Specify snapshotVersion and up to 2,000 rows: unique bookingId, provider and resource IDs, timezone-stamped start/end (ISO UTC or numeric offset), whole setupMinutes/cleanupMinutes 0–1,440, status active/cancelled. Buffered start is start−setup, end is end+cleanup. Cap report at 10,000 conflicts; narrow snapshot if exceeded.

## Expected fixture result
B1 buffered 03:20–04:45 UTC, overlaps B2 by provider (04:35–04:45) and B3 by resource (04:35–04:45). B3/B4 touch at 05:15 without overlap; B5 excluded. Two conflict pairs.

## Limits
Snapshot only, not a booking engine, live resource capacity, time-zone database, staffing, travel-time, or availability verification. Explicit offset timestamps must represent correct local offsets. A clean result does not guarantee availability.

## Verification
Offline Node VM checked JSON node and connection shape, types/versions, data envelopes and exact embedded fixture and logic including negative cases. Actual n8n import/runtime **not verified** (n8n executable not available). Original workflow logic and diagram.

[Workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
