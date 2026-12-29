# Peedeefff n8n library — seed 05

Six original manual n8n starters for appointment/session record review. Each includes import-format JSON, distinct synthetic fixture, setup guide and SVG.

- [Appointment attendance outcome audit](appointment-attendance-outcome-audit/README.md) — Service operations
- [Cancelled slot and opted-in waitlist review](cancelled-slot-waitlist-match/README.md) — Service operations
- [Appointment setup and cleanup conflict check](appointment-buffer-conflict-check/README.md) — Scheduling
- [Linked reschedule snapshot reconciliation](appointment-reschedule-state-reconcile/README.md) — Scheduling
- [Recorded service session credit reconciliation](service-session-credit-reconcile/README.md) — Service operations
- [Current slot confirmation evidence gate](appointment-confirmation-evidence-gate/README.md) — Scheduling

All inactive: Manual Trigger v1 and two Code v2 nodes. No real availability check, attendance tracking integration, calendar connection, payment, actual contact or account action. Outputs for human review.

Verification: `node --test test-workflows.cjs`, offline exact fixture/logic + topology and negative cases. Actual n8n import/runtime not verified because instance/CLI unavailable. Official compatibility references: [import/export](https://docs.n8n.io/workflows/export-import/), [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/), [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/), [data structure](https://docs.n8n.io/data/data-structure/). No upstream code copied.
