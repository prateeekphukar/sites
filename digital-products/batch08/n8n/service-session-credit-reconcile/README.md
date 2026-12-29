# Recorded service session credit reconciliation

**Category:** Service operations • **Manual only** • **Synthetic starter**

Reconcile supplied package allowance units with unique completed service-session rows that carry an evidence reference. Exclude pending and voided rows, flag holds and overage; no live credits or payment changes.

![Workflow diagram](diagram.svg)

## Setup
1. Open a private test n8n instance, create a blank workflow and import `workflow.json` through the editor. Confirm Manual Trigger → Synthetic fixture (Code v2) → Review allowance and usage (Code v2).
2. Keep inactive. Inspect both Code nodes and run manually on fixtures. Review the terminal node JSON. No credentials, destinations, external trigger or account action.
3. Fallback: if import fails, recreate those three nodes, set both Code nodes to JavaScript / Run Once for All Items, copy the respective `jsCode` strings from JSON into their editors, and connect left to right.
4. Execution input/output may be retained. Start with synthetic pseudonymous IDs; consider real data only in an authorized private instance with appropriate retention and access controls.

## Configuration
Packages with unique packageId, exact service ID, whole allowanceUnits ≥0. Rows with unique sessionId, packageId, service, status completed/pending/voided, units positive whole, and evidenceRef for completed. Count accepted completed units only; duplicate records held and affected package marked incomplete. Remaining may be negative: review overage.

## Expected fixture result
PK1 completed 3/5 units, remaining 2, one pending and one voided excluded. PK2 3/2, remaining -1 and overage hold. PK3 incomplete hold due missing evidence. No credits/payments changed.

## Limits
Evidence reference supplied, not opened. Credits are informational counts only, not verified entitlement, customer balance, invoice, refund or payment. Pending commitments and expiration not modeled; incomplete records may overstate remaining units. Verify source records before any action.

## Verification
Offline Node VM checked JSON node and connection shape, types/versions, data envelopes and exact embedded fixture and logic including negative cases. Actual n8n import/runtime **not verified** (n8n executable not available). Original workflow logic and diagram.

[Workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
