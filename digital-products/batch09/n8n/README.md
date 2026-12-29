# Peedeefff n8n library — seed 06

Six original inactive manual evidence-review workflows for household moves, shared equipment and meter readings. Each has import-format JSON, worked synthetic fixture, guide and original SVG.

- [Move box arrival manifest reconciliation](move-box-arrival-manifest-reconcile/README.md) — Household move
- [Move item condition evidence pairing](move-item-condition-evidence-pair/README.md) — Household move
- [Shared home essentials assignment review](shared-home-essentials-assignment-conflict/README.md) — Household setup
- [Shared gear loan capacity check](shared-gear-loan-capacity-check/README.md) — Community gear pooling
- [Gear return inspection record clearance](gear-return-inspection-clearance/README.md) — Community gear pooling
- [Utility meter reading discrepancy review](utility-meter-reading-discrepancy/README.md) — Household records

All use Manual Trigger v1 and two JavaScript Code v2 nodes. No external credentials, requests, actual purchases, payments, bookings, charges, equipment certification, data account changes or conclusions about liability. Output is for human review. Run `node --test test-workflows.cjs` for offline exact fixture and negative-case tests. Native n8n import/runtime unverified.

[Official import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
