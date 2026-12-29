# Seedling cohort stage quantity reconciliation

**Category:** Garden records • **Manual only** • **Synthetic starter**

Reconcile one cohort’s stage transfers and separately documented loss with actual recorded snapshot quantities.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance, use the editor workflow menu to import `workflow.json`. Keep inactive. Confirm Manual Trigger → Synthetic fixture (Code v2, JavaScript / Run Once for All Items) → Review (same mode).
2. Execute only the supplied synthetic fixture first. Compare terminal node JSON to the outcome below. There are no credential, API, file mutation, message, payment, scheduling or external request nodes.
3. If import fails, recreate those three built-in nodes and paste the two `jsCode` strings into the corresponding Code nodes. Connect in order. Verify the sample before adapting.
4. If adapting, replace the fixture object with a single private envelope that matches the following configuration. Explicit cutoff in ISO minute `YYYY-MM-DDTHH:MMZ` or signed offset, e.g. `2027-01-31T17:30+05:30`. Timestamps are normalized to UTC; no inferred locale or seconds. All IDs/references use exact nonblank trimmed text up to 80 characters. Every input array bounded to 10,000 rows. Use one reconciled snapshot and preserve evidence separately; ambiguous evidence requires human review.
5. Executions may retain inputs/outputs. Use fictional aliases here; actual records belong in private authorized instances under appropriate access/retention. Do not enter real owner/animal identity, address, keys, contact, medical, credential or account data in a shared workflow.

## Configuration
cohorts: cohortId, initialAt, initialRef, initialCounts object with seedling/potted/placed integer counts; transfers: cohortId, transferId, kind transfer/loss, fromStage, toStage (null for loss), positive units, recordedAt, evidenceRef; snapshots: cohortId, actualCounts, observedAt exactly cutoff, snapshotRef. Split/cohort merge not supported and must be reconciled separately; only same cohort stage movement strictly after initial snapshot. Optional fromCohortId/toCohortId must match cohortId if supplied; cross-cohort records are held.

## Worked synthetic result
C1 initial10, transfer4 and recorded loss1 gives 5 seedling/4 potted/0 placed matching snapshot; C2 derives5/3/0 vs recorded4/3/0 mismatch; C3 transfer exceeds available stage held.

Inspect `results`, held reasons and unlinked records (invalid identities), then `reviewRequired`. A matched record means supplied evidence conforms to the narrow check, not that evidence is authentic or complete. Empty or unresolved authoritative denominator is null rather than a zero or pass. Counts are distinct known source/partition/pair/copy/member IDs, not raw evidence rows; unlinked rows remain separate. Unlinked or held rows require review. No action is taken.

## Scope and limits
Read-only audit logic over supplied records. No animal medical/diet/medication advice, gardening/pesticide advice, viability prediction, hazardous craft guidance, physical safety certification, or actual contact, purchasing, file/account access or distribution. Use only fictional nonmedical/paper craft examples. Evidence labels do not establish the actual physical state or authenticity of records.

## Verification
Actual embedded Code nodes executed in isolated Node VM tests, with independently asserted fixtures, malformed/negative cases and topology checks. No installed n8n instance or native import/runtime verified; native compatibility remains unverified. Original code and SVG; no marketplace asset reuse.

[Official workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
