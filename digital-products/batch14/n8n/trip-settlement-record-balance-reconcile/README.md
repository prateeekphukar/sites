# Trip settlement recorded balance arithmetic

**Category:** Trip record reconciliation • **Manual only** • **Synthetic starter**

Review previously recorded transfer evidence against supplied approved opening net roster, preserving signed total. No suggested or actual transfers.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance, use the editor workflow menu to import `workflow.json`. Keep inactive. Confirm Manual Trigger → Synthetic fixture (Code v2, JavaScript / Run Once for All Items) → Review (same mode).
2. Execute only the supplied synthetic fixture first. Compare terminal node JSON to the outcome below. There are no credential, API, file mutation, message, payment, scheduling or external request nodes.
3. If import fails, recreate those three built-in nodes and paste the two `jsCode` strings into the corresponding Code nodes. Connect in order. Verify the sample before adapting.
4. If adapting, replace the fixture object with a single private envelope that matches the following configuration. Explicit cutoff in ISO minute `YYYY-MM-DDTHH:MMZ` or signed offset, e.g. `2027-01-31T17:30+05:30`. Timestamps are normalized to UTC; no inferred locale or seconds. All IDs/references use exact nonblank trimmed text up to 80 characters. Every input array bounded to 10,000 rows. Use one reconciled snapshot and preserve evidence separately; ambiguous evidence requires human review.
5. Executions may retain inputs/outputs. Use fictional aliases here; actual records belong in private authorized instances under appropriate access/retention. Do not enter real traveler identities, bank or payment details, protected book text or covers, confidential scan contents, private file paths, links, credentials or account data in a shared workflow.

## Configuration
scope: tripId/version/currency/status approved/openingAt/approvalRef; opening rows participantId/version/currency/signed integer netMinor/openingRef, unique roster and sum exactly0; transfers: tripId/version/currency/transferId/payerId/payeeId/amountMinor positive integer/status recorded/recordedAt/evidenceRef. Opening time ≤ recorded time ≤ cutoff. Apply +amount to payer net and -amount to payee net only for valid recorded transfers. Never recommend a transfer or establish bank settlement.

## Worked synthetic result
T1/T2 applied; T3 wrong currency and T4 self-transfer held. Known-only net P-A +200, P-B -200, P-C 0; total0.

Inspect `results`, held reasons and unlinked records (invalid identities), then `reviewRequired`. A matched record means supplied evidence conforms to the narrow check, not that evidence is authentic or complete. Empty or unresolved authoritative denominator is null rather than a zero or pass. Counts are distinct known source/partition/pair/copy/member IDs, not raw evidence rows; unlinked rows remain separate. Unlinked or held rows require review. No action is taken.

## Scope and limits
Metadata-only arithmetic/evidence review over fictional aliases. No bank connection, payment instruction, transfer recommendation, fairness, FX or financial advice. No actual book content, cover images, lookup, valuation, scan files, OCR or document edits. Supplied record evidence is not independently authenticated.

## Verification
Actual embedded Code nodes executed in isolated Node VM tests, with independently asserted fixtures, malformed/negative cases and topology checks. No installed n8n instance or native import/runtime verified; native compatibility remains unverified. Original code and SVG; no marketplace asset reuse.

[Official workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
