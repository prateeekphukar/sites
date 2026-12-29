# Peedeefff n8n library — seed 02

Five additional distinct manually executable original workflow JSON starters. Each includes a specific synthetic scenario, instructions, and diagram.

- [Purchase request review routing](purchase-request-routing/README.md) — Procurement
- [Supplier shipment performance roll-up](supplier-performance-rollup/README.md) — Procurement
- [SOP evidence gap checklist](sop-evidence-checklist/README.md) — Training
- [Return policy-parameter review](return-case-review/README.md) — Retail operations
- [Packaging dimensional mismatch review](packaging-dimensional-review/README.md) — Operations

Every workflow is deliberately inactive with only Manual Trigger v1 and two Code v2 nodes. Outputs are review aids. None approves, buys, refunds, certifies, ships, or sends anything. No credentials, external requests, destinations, account interactions or automatic triggers.

Run `node --test test-workflows.cjs` for offline tests (Node.js 18+). Harness evaluates the exact fixture and logic in fresh Node.js VM contexts. JSON shape, nodes, graph edges and output envelope checked; actual n8n import/runtime not verified because no local n8n executable/instance was available.

Official compatibility references: [Import/export](https://docs.n8n.io/workflows/export-import/), [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/), [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/), [Data structure](https://docs.n8n.io/data/data-structure/), [Manual Trigger source](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/ManualTrigger/ManualTrigger.node.ts), [Code node source](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/Code/Code.node.ts). No copied upstream code.
