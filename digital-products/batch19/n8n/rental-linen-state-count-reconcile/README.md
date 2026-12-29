# Rental linen state count reconcile

**Category:** Rental evidence • **Manual only** • **Synthetic starter**

Compare declared total count to explicit mutually exclusive linen state buckets, not guest-readiness or physical/cleanliness verification.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance, use the editor workflow menu to import `workflow.json`. Keep inactive. Confirm Manual Trigger → Synthetic fixture (Code v2, JavaScript / Run Once for All Items) → Review (same mode).
2. Execute only the supplied synthetic fixture first. Compare terminal node JSON to the outcome below. There are no credential, API, file mutation, message, payment, scheduling or external request nodes.
3. If import fails, recreate those three built-in nodes and paste the two `jsCode` strings into the corresponding Code nodes. Connect in order. Verify the sample before adapting.
4. If adapting, replace the fixture object with a single private envelope that matches the following configuration. Explicit cutoff in ISO minute `YYYY-MM-DDTHH:MMZ` or signed offset, e.g. `2027-01-31T17:30+05:30`. Timestamps are normalized to UTC; no inferred locale or seconds. Each scope also declares effectiveAt with explicit offset, no later than cutoff; stale evidence before this time is held. All IDs/references use exact nonblank trimmed text up to 80 characters. Every input array bounded to 10,000 rows. Use one reconciled snapshot and preserve evidence separately; ambiguous evidence requires human review.
5. Executions may retain inputs/outputs. Use fictional aliases here; actual records belong in private authorized instances under appropriate access/retention. Do not enter real brands, guest or worker identities, addresses, access codes, actual newsletter body or recipients, private links, credentials or account data in a shared workflow.

## Configuration
scope version/scopeRef/effectiveAt/propertyAlias/snapshotAlias; declaredTotals linenKind/unit/totalRowId/same scope/declaredTotal nonnegative integer/totalRef/recordedAt; bucketRecords linenKind/unit/bucket/recordId/same scope/quantity nonnegative integer/evidenceRef/observedAt. Exact four buckets: available_clean (user recorded available and clean label), in_use (recorded in use), away_laundry (recorded away), withdrawn (recorded not in circulation but included in declared total). One item unit in only one bucket, not independently verified. All four required incl explicit zero; no pooling units. Observation at/after declaration.

## Worked synthetic result
TOWEL-A 3+2+5+0=10 exact; SHEET-B sum5 vs8 difference -3; PILLOW-C missing withdrawn bucket, sum/difference null despite known zero other states.

Inspect `results`, held reasons and `unclassified` records (unlinked or unknown identities), then `reviewRequired`. A matched record means supplied evidence conforms to the narrow check, not that evidence is authentic or complete. Empty or unresolved authoritative denominator is null rather than a zero or pass. Known logical keys and quantities are separate from unresolved raw observations; unclassified held records remain separate. Quantity results describe only supplied valid evidence, not actual accepted or outstanding stock. Unlinked or held rows require review. No action is taken.

## Scope and limits
Metadata-only arithmetic/evidence review over fictional aliases. No catalog scraping, account access, live price changes, economic recommendations, actual booking, cleaning instruction, safety or guest-readiness claim, inventory movement, newsletter content, recipient data, link fetching, sending, tracking or external actions. Supplied evidence is not independently authenticated.

## Verification
Actual embedded Code nodes executed in isolated Node VM tests, with independently asserted fixtures, malformed/negative cases and topology checks. No installed n8n instance or native import/runtime verified; native compatibility remains unverified. Original code and SVG; no marketplace asset reuse.

[Official workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
