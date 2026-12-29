# Recorded section row interval progress review

**Category:** Knitting records • **Manual only** • **Synthetic starter**

Compare explicitly reported completed inclusive row ranges with versioned required row intervals. Do not generate knitting patterns or infer actual physical work.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance, use the editor workflow menu to import `workflow.json`. Keep inactive. Confirm Manual Trigger → Synthetic fixture (Code v2, JavaScript / Run Once for All Items) → Review (same mode).
2. Execute only the supplied synthetic fixture first. Compare terminal node JSON to the outcome below. There are no credential, API, file mutation, message, payment, scheduling or external request nodes.
3. If import fails, recreate those three built-in nodes and paste the two `jsCode` strings into the corresponding Code nodes. Connect in order. Verify the sample before adapting.
4. If adapting, replace the fixture object with a single private envelope that matches the following configuration. Explicit cutoff in ISO minute `YYYY-MM-DDTHH:MMZ` or signed offset, e.g. `2027-01-31T17:30+05:30`. Timestamps are normalized to UTC; no inferred locale or seconds. All IDs/references use exact nonblank trimmed text up to 80 characters. Every input array bounded to 10,000 rows. Use one reconciled snapshot and preserve evidence separately; ambiguous evidence requires human review.
5. Executions may retain inputs/outputs. Use fictional aliases here; actual records belong in private authorized instances under appropriate access/retention. Do not enter real student/learner identity, conversation content, dietary or personal records, addresses, credential or account data in a shared workflow.

## Configuration
sections: sectionId/version/firstRow/lastRow positive integer ≤1,000,000, requirementRef; reports: sectionId/reportId/version/status recorded or unknown/observedAt/evidenceRef/completedRanges each rangeId/firstRow/lastRow; recorded empty array means explicit zero only with evidence, unknown array must be empty. One snapshot per section. Inclusive row intervals; overlap or out-of-bounds held, adjacent intervals permitted.

## Worked synthetic result
S1 10/10=100%; S2 6/10=60% gaps 4–5 and 9–10; S3 explicitly zero 0/5=0%; S4 unknown null; S5 overlap held; S6 wrong version held.

Inspect `results`, held reasons and unlinked records (invalid identities), then `reviewRequired`. A matched record means supplied evidence conforms to the narrow check, not that evidence is authentic or complete. Empty or unresolved authoritative denominator is null rather than a zero or pass. Counts are distinct known source/partition/pair/copy/member IDs, not raw evidence rows; unlinked rows remain separate. Unlinked or held rows require review. No action is taken.

## Scope and limits
Read-only arithmetic/evidence review over supplied fictional records. No cooking, food safety, dietary, unit-density conversion, teaching certification, proficiency claim, knitting pattern/fit/needle advice, actual contact, purchase, distribution or account/file changes. Explicit record labels do not establish authenticity or outcomes.

## Verification
Actual embedded Code nodes executed in isolated Node VM tests, with independently asserted fixtures, malformed/negative cases and topology checks. No installed n8n instance or native import/runtime verified; native compatibility remains unverified. Original code and SVG; no marketplace asset reuse.

[Official workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
