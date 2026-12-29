# Peedeefff n8n starter library — seed 01

Five original manually executable workflow JSON starters, each with a synthetic fixture, a specific local transformation/report, and documentation with a visual workflow diagram.

- [Receipt normalization with exact minor units](receipt-normalization/README.md) — Bookkeeping
- [Stale task review queue](stale-task-queue/README.md) — Productivity
- [Configurable JSON record quality gate](record-quality-gate/README.md) — Data quality
- [Manual intake payload validation](intake-payload-validation/README.md) — Operations
- [Catalog key duplicate review](catalog-duplicate-review/README.md) — Catalog

Each workflow is inactive and uses three built-in nodes: Manual Trigger version 1, Code version 2 for fixtures, and Code version 2 for logic. No Webhook, Schedule, HTTP Request, secrets, credential references, API connection, or destination nodes. These files are meant for user's authorized test n8n instance, not production deployment.

## Verification
Run `node --test test-workflows.cjs` (Node.js 18+ standard modules). Unit harness uses Node VM with no network or filesystem APIs provided to workflow code; connection and output shapes checked. Actual n8n import/runtime not tested because no installed instance or CLI was available. Official sources consulted:
- [Import/export JSON](https://docs.n8n.io/workflows/export-import/)
- [Manual Trigger node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/)
- [Code node v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/)
- [Data item envelopes](https://docs.n8n.io/data/data-structure/)
- [Manual Trigger source](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/ManualTrigger/ManualTrigger.node.ts)
- [Code node source](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/Code/Code.node.ts)

No upstream code copied. Generated logic and diagrams are original.
