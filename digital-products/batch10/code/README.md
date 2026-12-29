# Batch 10 • Offline record-review JS utilities

Six original dependency-free Node.js 18+ command line utilities. Each folder contains runnable module, worked sample, independently specified expected output, detailed use guide and original SVG review diagram. Keep batch-level common.mjs/run.mjs/test.mjs with the folders.

- [Report source freshness at cutoff](report-source-freshness-cutoff-gate/README.md) — Confirm required source refresh records were successful and not too old at the reporting cutoff, distinguishing optional sources from mandatory ones.
- [Report required partition coverage](report-required-partition-coverage/README.md) — Check if each expected report data slice is represented by one distinct confirmed record within the exact designated period, without treating refresh activity as completeness.
- [Controlled document distribution acknowledgement](controlled-document-distribution-acknowledgement/README.md) — Check whether designated recipients have exact revision-specific acknowledgement evidence in chronological order, without interpreting acknowledgement as actual reading.
- [Superseded copy retrieval audit](superseded-document-copy-retrieval-audit/README.md) — Review the known register of old document copies against dated withdrawal or replacement records, without changing files or assuming the register is complete.
- [Membership dues evidence allocation](membership-dues-evidence-allocation/README.md) — Reconcile supplied member-period-currency obligations with evidenced receipt allocations, allowing explicit multi-period split receipts and holding ambiguous or overallocated amounts.
- [Membership roster effective status reconcile](membership-roster-effective-status-reconcile/README.md) — Compare an exact as-of roster with explicit chronological membership events and separate future events from effective status.

## Run and verify

`node run.mjs report-source-freshness-cutoff-gate report-source-freshness-cutoff-gate/sample.json`

`node --test test.mjs` — 59 actual tests passed, including six complete CLI comparisons with independently authored expected JSON, malformed inputs, exact timestamps/periods, ambiguous evidence and negative cases. All six run locally on synthetic data; no credentialed API or external action. Outputs may not be directly interchangeable with records in other platform-specific versions of the same workflow. Tests do not validate actual real-world records or prove legal compliance, data accuracy or payment status.
