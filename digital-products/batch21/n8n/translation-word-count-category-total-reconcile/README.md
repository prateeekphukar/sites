# Translation word count category total reconcile

**Category:** Translation metadata • **Manual only** • **Synthetic starter**

Compare recorded whole-word analysis category totals from one declared report against its reported whole source total. No text, translation generation, linguistic judgments or pricing.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance, use the editor workflow menu to import `workflow.json`. Keep inactive. Confirm Manual Trigger → Synthetic fixture (Code v2, JavaScript / Run Once for All Items) → Review (same mode).
2. Execute only the supplied synthetic fixture first. Compare terminal node JSON to the outcome below. There are no credential, API, file mutation, message, payment, scheduling or external request nodes.
3. If import fails, recreate those three built-in nodes and paste the two `jsCode` strings into the corresponding Code nodes. Connect in order. Verify the sample before adapting.
4. If adapting, replace the fixture object with a single private envelope that matches the following configuration. Explicit cutoff in ISO minute `YYYY-MM-DDTHH:MMZ` or signed offset, e.g. `2027-01-31T17:30+05:30`. Timestamps are normalized to UTC; no inferred locale or seconds. Each scope also declares effectiveAt with explicit offset, no later than cutoff; stale evidence before this time is held. All IDs/references use exact nonblank trimmed text up to 80 characters. Every input array bounded to 10,000 rows. Use one reconciled snapshot and preserve evidence separately; ambiguous evidence requires human review.
5. Executions may retain inputs/outputs. Use fictional aliases here; actual records belong in private authorized instances under appropriate access/retention. Do not enter real growers, clients, private documents, actual terms, artwork or personal data, private links, credentials or account data in a shared workflow.

## Configuration
scope version/scopeRef/effectiveAt/jobAlias/documentRevision/sourceLanguageAlias/targetLanguageAlias distinct opaque aliases; reports reportKey/reportRowId/same scope/reportedTotal nonnegative integer/expectedCategories unique nonempty subset new/exact/fuzzy/repetition/other/categoriesExclusiveComplete explicit true/reportRef/recordedAt; categoryRecords reportKey/recordId/same scope/category/wordCount nonnegative integer/evidenceRef/observedAt. Exact report key; no mixed reports. Declare disjoint complete categories, not independently verified; zero explicit. Missing report key on category holds aggregate because scope unknown.

## Worked synthetic result
A category total120 exact incl explicit other0; B sum11 vs10 difference+1; C missing exact category held, not assumed zero; D missing admin held, required category remains known.

Inspect `results`, held reasons and `unclassified` records (unlinked or unknown identities), then `reviewRequired`. A matched record means supplied evidence conforms to the narrow check, not that evidence is authentic or complete. Empty or unresolved authoritative denominator is null rather than a zero or pass. Known logical keys and quantities are separate from unresolved raw observations; unclassified held records remain separate. Quantity results describe only supplied valid evidence, not actual accepted or outstanding stock. Unlinked or held rows require review. No action is taken.

## Scope and limits
Metadata-only arithmetic/evidence review over fictional aliases. No agriculture or food-safety advice, actual translation or linguistics claim, real client, actual artwork or approval, financial or legal advice, valuation, rights, marketplace, communication or external actions. Supplied evidence is not independently authenticated.

## Verification
Actual embedded Code nodes executed in isolated Node VM tests, with independently asserted fixtures, malformed/negative cases and topology checks. No installed n8n instance or native import/runtime verified; native compatibility remains unverified. Original code and SVG; no marketplace asset reuse.

[Official workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
