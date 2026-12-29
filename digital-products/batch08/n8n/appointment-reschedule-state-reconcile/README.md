# Linked reschedule snapshot reconciliation

**Category:** Scheduling • **Manual only** • **Synthetic starter**

Reconcile bidirectionally linked old/new booking records from one provided snapshot and verify exactly one recorded active. Stale versions, shared/duplicate IDs, pending/invalid state or missing links held for owner review.

![Workflow diagram](diagram.svg)

## Setup
1. Open a private test n8n instance, create a blank workflow and import `workflow.json` through the editor. Confirm Manual Trigger → Synthetic fixture (Code v2) → Reconcile recorded states (Code v2).
2. Keep inactive. Inspect both Code nodes and run manually on fixtures. Review the terminal node JSON. No credentials, destinations, external trigger or account action.
3. Fallback: if import fails, recreate those three nodes, set both Code nodes to JavaScript / Run Once for All Items, copy the respective `jsCode` strings from JSON into their editors, and connect left to right.
4. Execution input/output may be retained. Start with synthetic pseudonymous IDs; consider real data only in an authorized private instance with appropriate retention and access controls.

## Configuration
Provide `snapshotVersion`, booking records id, version, state active/inactive/pending, old record `replacedBy`, new record `replacesId`. Rows have distinct requestId, oldId, newId and version. Each booking may appear in at most one pair per run; split chains deliberately after reviewing links.

## Expected fixture result
R1 replacement recorded active; R2 both active held; R3 pending held; R4 old recorded active; R5 missing/stale held. No real changes.

## Limits
Recorded state and links only. A ready pair is not proof of valid rescheduling, calendar update, availability, cancellation, notifications or payment changes. No calendar connection or account writes.

## Verification
Offline Node VM checked JSON node and connection shape, types/versions, data envelopes and exact embedded fixture and logic including negative cases. Actual n8n import/runtime **not verified** (n8n executable not available). Original workflow logic and diagram.

[Workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
