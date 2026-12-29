# Purchase request review routing

**Category:** Procurement • **Manual only** • **Synthetic starter**

Validate purchase-request completeness and integer minor-unit arithmetic, then label drafts for standard or enhanced review using the supplied threshold. This is not an approval or order.

![Workflow diagram](diagram.svg)

## Setup
1. In your own test n8n instance, create a blank workflow and select Import JSON in the workflow menu. Load the supplied `workflow.json`; confirm three nodes: Manual Trigger → Synthetic fixture (Code v2) → Classify draft routes (Code v2).
2. Keep inactive. Inspect each Code node and run manually (Execute Workflow). Review the final node JSON. No credentials, destinations or automatic triggers.
3. If import is rejected, create those three nodes manually, set both Code nodes to JavaScript / Run Once for All Items, and paste the matching `jsCode` fields from the JSON into their editors. Connect left to right.
4. Execution inputs/outputs may be retained by n8n. Use synthetic fixtures first; only authorized data in a properly configured private instance. Never enable automatic or real account actions from this starter.

## Configuration
Edit `currency` (USD/EUR/GBP/INR/CAD/AUD, exactly as written) and `thresholdMinor` in integer minor units. Each unique request requires `id`, `item`, `supplier`, `reason`, `quantity` (1–100,000), `unitMinor` (positive integer), and matching `currency`. Requests at or above the threshold enter enhanced review; both routes still require human approval.

## Expected result
P1 total 50000 INR minor units enters standard review. P2 exactly 100000 enters enhanced review. P3 missing supplier and P4 wrong currency held; approved and purchased remain zero.

## Limits
No approval decision, procurement rules beyond the supplied example threshold, PO creation, supplier contact, money movement, tax or currency conversion. Configure authorized business thresholds and policy externally.

## Verification
The node type/version, JSON workflow shape, graph connections, data envelopes, and exact code with synthetic edge cases were tested in an offline Node VM harness. Actual n8n import/runtime **not verified** (n8n unavailable). No live services used. Original logic and diagram.

[Import/export guide](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [n8n data structure](https://docs.n8n.io/data/data-structure/)
