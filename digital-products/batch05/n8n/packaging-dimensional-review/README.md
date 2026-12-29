# Packaging dimensional mismatch review

**Category:** Operations • **Manual only** • **Synthetic starter**

Compare expected and measured package dimension triples in integer millimetres with an explicit per-axis tolerance. Optional rotation-neutral comparison sorts dimensions largest to smallest.

![Workflow diagram](diagram.svg)

## Setup
1. In your own test n8n instance, create a blank workflow and select Import JSON in the workflow menu. Load the supplied `workflow.json`; confirm three nodes: Manual Trigger → Synthetic fixture (Code v2) → Compare millimetre dimensions (Code v2).
2. Keep inactive. Inspect each Code node and run manually (Execute Workflow). Review the final node JSON. No credentials, destinations or automatic triggers.
3. If import is rejected, create those three nodes manually, set both Code nodes to JavaScript / Run Once for All Items, and paste the matching `jsCode` fields from the JSON into their editors. Connect left to right.
4. Execution inputs/outputs may be retained by n8n. Use synthetic fixtures first; only authorized data in a properly configured private instance. Never enable automatic or real account actions from this starter.

## Configuration
Set `toleranceMm` integer 0–10000 and `allowRotation` true/false. Rows need unique `id`, `units` exactly mm, `expected` and `measured` arrays of exactly three positive integer millimetres (1–10,000,000). If rotation is false, use consistent length/width/height order in both arrays. A difference equal to tolerance is within tolerance.

## Expected result
B1 is within tolerance after rotation-neutral sorting (delta [0,1,0]); B2 +5 mm exceeds tolerance; B3 wrong units and B4 zero measured dimension held. One within, one mismatch, two held; no changes made.

## Limits
Dimensional mismatch review only. Does not establish fit, strength, shipping requirements, freight costs, dimensional weight, product safety or certify packaging. If orientation matters, disable rotation sorting. No procurement, shipping or account changes.

## Verification
The node type/version, JSON workflow shape, graph connections, data envelopes, and exact code with synthetic edge cases were tested in an offline Node VM harness. Actual n8n import/runtime **not verified** (n8n unavailable). No live services used. Original logic and diagram.

[Import/export guide](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [n8n data structure](https://docs.n8n.io/data/data-structure/)
