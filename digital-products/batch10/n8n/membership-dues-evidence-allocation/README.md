# Membership dues record allocation review

**Category:** Member records • **Manual only** • **Synthetic starter**

Review explicit member-period obligation records matched to confirmed receipt allocations in the same currency. Integer minor units only; never sum mixed currencies or initiate charges.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance, use the editor workflow menu to import `workflow.json`. Keep inactive. Confirm Manual Trigger → Synthetic fixture (Code v2, JavaScript / Run Once for All Items) → Review (same mode).
2. Execute only the supplied synthetic fixture first. Compare terminal node JSON to the outcome below. There are no credential, API, file mutation, message, payment, scheduling or external request nodes.
3. If import fails, recreate those three built-in nodes and paste the two `jsCode` strings into the corresponding Code nodes. Connect in order. Verify the sample before adapting.
4. If adapting, replace the fixture object with a single private envelope that matches the following configuration. Explicit cutoff in ISO minute `YYYY-MM-DDTHH:MMZ` or signed offset, e.g. `2027-01-31T17:30+05:30`. Timestamps are normalized to UTC; no inferred locale or seconds. All IDs/references use exact nonblank trimmed text up to 80 characters. Every input array bounded to 10,000 rows. Use one reconciled snapshot and preserve evidence separately; ambiguous evidence requires human review.
5. Executions may retain inputs/outputs. Use fictional aliases here; actual records belong in private authorized instances under appropriate access/retention. Do not enter real contact, billing, address, minor, credential or account data in a shared workflow.

## Configuration
obligations: obligationId, memberAlias, period, currency (three uppercase letters), status due/waived/exempt, amountMinor (0 for waived/exempt), obligationRef; receipts: receiptId, memberAlias, period, currency, positive amountMinor, status confirmed, receivedAt, evidenceRef; allocations: allocationId, receiptId, obligationId, positive amountMinor. One obligation per member-period-currency; receipts cannot be allocated beyond their recorded amount. Explicit evidence is not bank confirmation.

## Worked synthetic result
O1 exact, O2 partial 400/1000, O3 over obligation 1200/1000, O4 waived, O5 held currency mismatch, O6 no allocation; RC5 held.

Inspect `results`, held reasons and unlinked records (invalid identities), then `reviewRequired`. A matched record means supplied evidence conforms to the narrow check, not that evidence is authentic or complete. Empty or unresolved authoritative denominator is null rather than a zero or pass. Counts are distinct known source/partition/pair/copy/member IDs, not raw evidence rows; unlinked rows remain separate. Unlinked or held rows require review. No action is taken.

## Scope and limits
Read-only audit logic over supplied records, not a live integration, compliance claim, financial/legal advice, document retrieval, evidence authentication, membership decision or guarantee. No outside contact, charging, collection, file deletion, access enforcement or actual report publication. Status cannot establish real-world receipt, reading, permission or truthful source contents.

## Verification
Actual embedded Code nodes executed in isolated Node VM tests, with independently asserted fixtures, malformed/negative cases and topology checks. No installed n8n instance or native import/runtime verified; native compatibility remains unverified. Original code and SVG; no marketplace asset reuse.

[Official workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
