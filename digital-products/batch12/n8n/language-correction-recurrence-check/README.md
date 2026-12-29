# Language correction recurrence evidence review

**Category:** Learning records • **Manual only** • **Synthetic starter**

Review later independent context outcomes explicitly recorded against an evidenced verified baseline correction. No automatic grading.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance, use the editor workflow menu to import `workflow.json`. Keep inactive. Confirm Manual Trigger → Synthetic fixture (Code v2, JavaScript / Run Once for All Items) → Review (same mode).
2. Execute only the supplied synthetic fixture first. Compare terminal node JSON to the outcome below. There are no credential, API, file mutation, message, payment, scheduling or external request nodes.
3. If import fails, recreate those three built-in nodes and paste the two `jsCode` strings into the corresponding Code nodes. Connect in order. Verify the sample before adapting.
4. If adapting, replace the fixture object with a single private envelope that matches the following configuration. Explicit cutoff in ISO minute `YYYY-MM-DDTHH:MMZ` or signed offset, e.g. `2027-01-31T17:30+05:30`. Timestamps are normalized to UTC; no inferred locale or seconds. All IDs/references use exact nonblank trimmed text up to 80 characters. Every input array bounded to 10,000 rows. Use one reconciled snapshot and preserve evidence separately; ambiguous evidence requires human review.
5. Executions may retain inputs/outputs. Use fictional aliases here; actual records belong in private authorized instances under appropriate access/retention. Do not enter real student/learner identity, conversation content, dietary or personal records, addresses, credential or account data in a shared workflow.

## Configuration
baseline: baselineId/errorKey/contextId/evidenceRef/correctedAt/verified true; checks: checkId/errorKey/baselineId/contextId/evidenceRef/observedAt/outcome recurrence/corrected/unassessed. Exact same context cannot be reused; follow-up strictly later and at/before cutoff. Multiple independently recorded contexts allowed; repeated same error-context held.

## Worked synthetic result
KEY-A 1 recurrence and 1 corrected out of 2 assessed contexts =50%; unassessed excluded. KEY-B no follow-up, ratio null; KEY-C replay context held.

Inspect `results`, held reasons and unlinked records (invalid identities), then `reviewRequired`. A matched record means supplied evidence conforms to the narrow check, not that evidence is authentic or complete. Empty or unresolved authoritative denominator is null rather than a zero or pass. Counts are distinct known source/partition/pair/copy/member IDs, not raw evidence rows; unlinked rows remain separate. Unlinked or held rows require review. No action is taken.

## Scope and limits
Read-only arithmetic/evidence review over supplied fictional records. No cooking, food safety, dietary, unit-density conversion, teaching certification, proficiency claim, knitting pattern/fit/needle advice, actual contact, purchase, distribution or account/file changes. Explicit record labels do not establish authenticity or outcomes.

## Verification
Actual embedded Code nodes executed in isolated Node VM tests, with independently asserted fixtures, malformed/negative cases and topology checks. No installed n8n instance or native import/runtime verified; native compatibility remains unverified. Original code and SVG; no marketplace asset reuse.

[Official workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
