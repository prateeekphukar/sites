# Peedeefff n8n library — seed 03

Six additional original version-aware/manual review starter workflows for client delivery, support and handoff quality. Each includes import-format JSON, synthetic fixture, detailed README and original SVG.

- [Versioned scope baseline delta review](scope-baseline-delta/README.md) — Client delivery
- [Handoff exception remediation review](handoff-exception-remediation/README.md) — Client delivery
- [Versioned support escalation and redaction review](support-policy-escalation/README.md) — Support operations
- [Version and authority feedback conflict review](client-feedback-conflict-resolution/README.md) — Client delivery
- [Versioned dependency change impact review](change-impact-dependency-review/README.md) — Client delivery
- [Acceptance defect and versioned retest coverage](acceptance-defect-retest-coverage/README.md) — Delivery quality

All inactive, using Manual Trigger v1 and two Code v2 nodes. No credentials, outside requests, automatic trigger, live approval, reply, external message, task creation or file changes. This is a collection of review artifacts, not a live approval platform or QA certification.

Run `node --test test-workflows.cjs` to validate with Node.js 18+ offline. Exact embedded business logic and topology checked using synthetic fixtures and negative cases. **Actual n8n import/runtime not verified** (n8n not installed locally).

Official format references: [workflow import/export](https://docs.n8n.io/workflows/export-import/), [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/), [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/), [data structure](https://docs.n8n.io/data/data-structure/), [Manual Trigger source](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/ManualTrigger/ManualTrigger.node.ts), [Code source](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/Code/Code.node.ts). No upstream code copied.
