# Current slot confirmation evidence gate

**Category:** Scheduling • **Manual only** • **Synthetic starter**

Check supplied confirmation evidence against one current active booking record, matching slot and version with an approved list of channel labels, nonempty evidence reference and timestamp no later than asOf. No send.

![Workflow diagram](diagram.svg)

## Setup
1. Open a private test n8n instance, create a blank workflow and import `workflow.json` through the editor. Confirm Manual Trigger → Synthetic fixture (Code v2) → Review confirmation records (Code v2).
2. Keep inactive. Inspect both Code nodes and run manually on fixtures. Review the terminal node JSON. No credentials, destinations, external trigger or account action.
3. Fallback: if import fails, recreate those three nodes, set both Code nodes to JavaScript / Run Once for All Items, copy the respective `jsCode` strings from JSON into their editors, and connect left to right.
4. Execution input/output may be retained. Start with synthetic pseudonymous IDs; consider real data only in an authorized private instance with appropriate retention and access controls.

## Configuration
Set `asOf` timezone-stamped minute, distinct `allowedChannels`, `bookings` with bookingId, slotId, current version, state. Confirmation rows need unique confirmationId, bookingId, slotId, version, confirmationRef, channel and recordedAt timezone timestamp. Duplicate booking source IDs are deliberately held.

## Expected fixture result
C1 matches; C2 stale slot/version and unlisted channel; C3 cancelled state; C4 missing reference and future timestamp. One record match, zero sends or changes.

## Limits
No validation of actual contact information, delivery, proof receipt, current availability or user permission to send. Channel labels and references are supplied not verified; a match does not prove recipient got a confirmation. No messaging, calendar access, booking or account actions.

## Verification
Offline Node VM checked JSON node and connection shape, types/versions, data envelopes and exact embedded fixture and logic including negative cases. Actual n8n import/runtime **not verified** (n8n executable not available). Original workflow logic and diagram.

[Workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
