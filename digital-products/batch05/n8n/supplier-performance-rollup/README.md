# Supplier shipment performance roll-up

**Category:** Procurement • **Manual only** • **Synthetic starter**

Summarize supplier shipment records, counting complete shipments and on-time completions, open shipments, received units and defect units. Percentages use explicit denominators, not composite rankings.

![Workflow diagram](diagram.svg)

## Setup
1. In your own test n8n instance, create a blank workflow and select Import JSON in the workflow menu. Load the supplied `workflow.json`; confirm three nodes: Manual Trigger → Synthetic fixture (Code v2) → Summarize delivery evidence (Code v2).
2. Keep inactive. Inspect each Code node and run manually (Execute Workflow). Review the final node JSON. No credentials, destinations or automatic triggers.
3. If import is rejected, create those three nodes manually, set both Code nodes to JavaScript / Run Once for All Items, and paste the matching `jsCode` fields from the JSON into their editors. Connect left to right.
4. Execution inputs/outputs may be retained by n8n. Use synthetic fixtures first; only authorized data in a properly configured private instance. Never enable automatic or real account actions from this starter.

## Configuration
Each shipment row needs unique `shipmentId`, `supplier` identifier, due date YYYY-MM-DD, `receivedDate` (last/final receipt date if any units received; null for none), and integer `orderedUnits` >0, `receivedUnits`, `defectUnits` (nonnegative). Received units cannot exceed ordered; defects cannot exceed received. Fully received lines count as completed. Defect percentage = defects/received; on-time percentage = on-time fully received/completed. No denominator produces null.

## Expected result
DEMO-A: 3 shipments, 2 complete, 1 open, 50% on-time completed, 30 received and 1 defect → 3.33%. DEMO-B: 1 valid shipment, 100% on-time, 0% defects. S5 held for inconsistent quantity.

## Limits
Input rows represent shipment-level snapshots, not individual receipts. Partial deliveries are open until complete, dates supplied by user. No supplier scoring, punishment, vendor updates, tracking service, or real performance claim.

## Verification
The node type/version, JSON workflow shape, graph connections, data envelopes, and exact code with synthetic edge cases were tested in an offline Node VM harness. Actual n8n import/runtime **not verified** (n8n unavailable). No live services used. Original logic and diagram.

[Import/export guide](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [n8n data structure](https://docs.n8n.io/data/data-structure/)
