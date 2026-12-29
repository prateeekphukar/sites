# Vehicle full-fill interval fuel evidence

**Category:** Vehicle evidence records • **Manual only** • **Synthetic starter**

Compute observed distance per closing-plus-partial fill volume only for a declared complete record interval and explicit full-fill anchors. Not fuel economy, driving or financial advice.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance, use the editor workflow menu to import `workflow.json`. Keep inactive. Confirm Manual Trigger → Synthetic fixture (Code v2, JavaScript / Run Once for All Items) → Review (same mode).
2. Execute only the supplied synthetic fixture first. Compare terminal node JSON to the outcome below. There are no credential, API, file mutation, message, payment, scheduling or external request nodes.
3. If import fails, recreate those three built-in nodes and paste the two `jsCode` strings into the corresponding Code nodes. Connect in order. Verify the sample before adapting.
4. If adapting, replace the fixture object with a single private envelope that matches the following configuration. Explicit cutoff in ISO minute `YYYY-MM-DDTHH:MMZ` or signed offset, e.g. `2027-01-31T17:30+05:30`. Timestamps are normalized to UTC; no inferred locale or seconds. All IDs/references use exact nonblank trimmed text up to 80 characters. Every input array bounded to 10,000 rows. Use one reconciled snapshot and preserve evidence separately; ambiguous evidence requires human review.
5. Executions may retain inputs/outputs. Use fictional aliases here; actual records belong in private authorized instances under appropriate access/retention. Do not enter real owner, customer, vehicle or account identifiers, addresses, financial details, private links, credentials or account data in a shared workflow.

## Configuration
scope version/scopeRef; intervals intervalKey/intervalRowId/vehicleAlias/version/distanceUnit km or mi/volumeUnit L or US-gal/openingFillId/closingFillId/intervalRef/recordSetComplete explicit true; fills intervalKey/fillId/vehicleAlias/version/distanceUnit/volumeUnit/fillType full or partial/odometer nonnegative integer/volume positive numeric ≤1e9/evidenceRef/observedAt. Exact distinct full anchors, strict chronological intermediate partials only within bounds, nondecreasing odometer, positive anchor distance. At most one declared interval per vehicle alias in an invocation; multiple intervals for the same vehicle held even if disjoint, so overlapping windows cannot double count. Shared boundary fill ID or evidence reuse across intervals held; evaluate consecutive intervals separately. Repeated IDs/evidence or unknown completeness held. Closing + intermediate partials only; do not include opening volume. Ratio distance / volume, not inferred actual consumption or performance certification.

## Worked synthetic result
A distance100, partial5 + closing15 =20 L; opening20 excluded; observed ratio5 km/L. B zero distance held. C missing full anchor held.

Inspect `results`, held reasons and `unclassified` records (unlinked or unknown identities), then `reviewRequired`. A matched record means supplied evidence conforms to the narrow check, not that evidence is authentic or complete. Empty or unresolved authoritative denominator is null rather than a zero or pass. Known logical keys and quantities are separate from unresolved raw observations; unclassified held records remain separate. Quantity results describe only supplied valid evidence, not actual accepted or outstanding stock. Unlinked or held rows require review. No action is taken.

## Scope and limits
Metadata-only arithmetic/evidence review over fictional aliases. No legal disposition, ownership or payout recommendation, commission calculations, pattern copy, cutting or fit guidance, route inference, driving or maintenance instructions, tax or financial advice, payment or actual external actions. Supplied evidence is not independently authenticated.

## Verification
Actual embedded Code nodes executed in isolated Node VM tests, with independently asserted fixtures, malformed/negative cases and topology checks. No installed n8n instance or native import/runtime verified; native compatibility remains unverified. Original code and SVG; no marketplace asset reuse.

[Official workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
