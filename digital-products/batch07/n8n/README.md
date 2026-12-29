# Peedeefff n8n library — seed 04

Six original manually executable review workflow starters focused on households, students, and creators. Each includes a synthetic fixture, specific offline business logic, setup guide, and original SVG.

- [Warranty evidence record readiness](warranty-evidence-readiness/README.md) — Household organization
- [Pantry label-date review queue](pantry-use-first-review/README.md) — Household organization
- [Assignment deadline capacity check](assignment-deadline-capacity-check/README.md) — Student planning
- [Assignment submission evidence readiness](assignment-submission-evidence-check/README.md) — Student planning
- [Recorded asset usage scope review](asset-usage-scope-review/README.md) — Creator operations
- [Asset attribution record completeness](asset-attribution-completeness/README.md) — Creator operations

All inactive and contain only Manual Trigger v1 and two Code v2 nodes. No credential reference, external requests, automatic trigger, claims, homework, actual submission, legal decision, rights inference, purchase, publication or account changes.

Offline tests: `node --test test-workflows.cjs`. Exact embedded fixture and logic tested in Node VM with structural checks. Actual n8n import/runtime not verified (n8n instance/CLI unavailable).
Official compatibility references: [Import/export](https://docs.n8n.io/workflows/export-import/), [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/), [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/), [data structure](https://docs.n8n.io/data/data-structure/), [Manual Trigger source](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/ManualTrigger/ManualTrigger.node.ts), [Code source](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/Code/Code.node.ts). No upstream code copied.
