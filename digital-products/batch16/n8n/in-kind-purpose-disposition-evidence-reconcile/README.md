# In-kind purpose disposition evidence reconcile

**Category:** Noncash goods evidence • **Manual only** • **Synthetic starter**

Compare recorded restricted-purpose lot and eligible destination aliases to confirmed receipt observations. Not legal interpretation or beneficiary decision.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance, use the editor workflow menu to import `workflow.json`. Keep inactive. Confirm Manual Trigger → Synthetic fixture (Code v2, JavaScript / Run Once for All Items) → Review (same mode).
2. Execute only the supplied synthetic fixture first. Compare terminal node JSON to the outcome below. There are no credential, API, file mutation, message, payment, scheduling or external request nodes.
3. If import fails, recreate those three built-in nodes and paste the two `jsCode` strings into the corresponding Code nodes. Connect in order. Verify the sample before adapting.
4. If adapting, replace the fixture object with a single private envelope that matches the following configuration. Explicit cutoff in ISO minute `YYYY-MM-DDTHH:MMZ` or signed offset, e.g. `2027-01-31T17:30+05:30`. Timestamps are normalized to UTC; no inferred locale or seconds. All IDs/references use exact nonblank trimmed text up to 80 characters. Every input array bounded to 10,000 rows. Use one reconciled snapshot and preserve evidence separately; ambiguous evidence requires human review.
5. Executions may retain inputs/outputs. Use fictional aliases here; actual records belong in private authorized instances under appropriate access/retention. Do not enter real household, donor or service account identifiers, addresses, financial details, private links, credentials or account data in a shared workflow.

## Configuration
scope version/scopeRef; lots lotKey/lotRowId/itemAlias/unit/purpose/version/approvedQuantity positive integer/approvalRef/receivedAt/allowedDestinations unique nonempty aliases; dispositions eventId/transferKey/lotKey/itemAlias/unit/purpose/version/destinationAlias/quantity positive integer/status assigned/sent/received_confirmed/evidenceRef/observedAt. Exact transfer key permits lifecycle observations with same count and destination; duplicate stage or contradictory chronology held. Only confirmed receipt counts. No pooled units.

## Worked synthetic result
A confirmed3 outstanding5, one pending transfer; assigned plus confirmed same transfer counted once. B confirmed4 outstanding0. C unknown destination held, confirmed/outstanding null.

Inspect `results`, held reasons and `unclassified` records (unlinked or unknown identities), then `reviewRequired`. A matched record means supplied evidence conforms to the narrow check, not that evidence is authentic or complete. Empty or unresolved authoritative denominator is null rather than a zero or pass. Known logical keys and quantities are separate from unresolved raw observations; unclassified held records remain separate. Quantity results describe only supplied valid evidence, not actual accepted or outstanding stock. Unlinked or held rows require review. No action is taken.

## Scope and limits
Metadata-only arithmetic/evidence review over fictional aliases. No hazardous repair, compatibility or physical safety claim, actual service instruction, donor or beneficiary contact, actual inventory movement, valuation, tax or legal advice, tariff computation, financial advice or payment. Supplied evidence is not independently authenticated.

## Verification
Actual embedded Code nodes executed in isolated Node VM tests, with independently asserted fixtures, malformed/negative cases and topology checks. No installed n8n instance or native import/runtime verified; native compatibility remains unverified. Original code and SVG; no marketplace asset reuse.

[Official workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
