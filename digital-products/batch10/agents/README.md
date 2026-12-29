# Batch 10 • Portable agent packs

Six independent read-only review definitions. Each includes system instructions, strict JSON schemas, fictional input and expected output, evaluation rubric, four planned behavior cases, original workflow diagram, and deployment limitations. No model or live host was executed.

- [Report Source Freshness Gate](report-source-freshness-cutoff-gate/SYSTEM.md) — Test required source refresh evidence at an explicit report cutoff, without inferring coverage or live connectivity.
- [Report Partition Coverage](report-required-partition-coverage/SYSTEM.md) — Reconcile explicitly required report source slices to distinct received evidence, not refresh recency.
- [Document Distribution Acknowledgement](controlled-document-distribution-acknowledgement/SYSTEM.md) — Check whether designated recipients have recorded acknowledgements of the exact currently issued revision.
- [Superseded Copy Retrieval Audit](superseded-document-copy-retrieval-audit/SYSTEM.md) — Compare known old revision copy IDs to unique withdrawal or replacement records.
- [Membership Dues Evidence Allocation](membership-dues-evidence-allocation/SYSTEM.md) — Match a member-period obligation to unique confirmed receipt allocations without charging, collecting or assigning access.
- [Membership Roster Status Reconcile](membership-roster-effective-status-reconcile/SYSTEM.md) — Reconstruct recorded membership state at an explicit cutoff from valid ordered events and compare a supplied roster snapshot.

Use a specialized host only with user authorization and read-only capabilities. No live service, medical/legal/financial advice, account changes, file deletion, charges, messaging, or compliance guarantees.
