# Translation glossary required term review coverage

**Category:** Translation metadata • **Manual only** • **Synthetic starter**

Reconcile generic glossary term alias review evidence against declared required terms and document/glossary revision. No real words, translations or language-quality certification.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance, use the editor workflow menu to import `workflow.json`. Keep inactive. Confirm Manual Trigger → Synthetic fixture (Code v2, JavaScript / Run Once for All Items) → Review (same mode).
2. Execute only the supplied synthetic fixture first. Compare terminal node JSON to the outcome below. There are no credential, API, file mutation, message, payment, scheduling or external request nodes.
3. If import fails, recreate those three built-in nodes and paste the two `jsCode` strings into the corresponding Code nodes. Connect in order. Verify the sample before adapting.
4. If adapting, replace the fixture object with a single private envelope that matches the following configuration. Explicit cutoff in ISO minute `YYYY-MM-DDTHH:MMZ` or signed offset, e.g. `2027-01-31T17:30+05:30`. Timestamps are normalized to UTC; no inferred locale or seconds. Each scope also declares effectiveAt with explicit offset, no later than cutoff; stale evidence before this time is held. All IDs/references use exact nonblank trimmed text up to 80 characters. Every input array bounded to 10,000 rows. Use one reconciled snapshot and preserve evidence separately; ambiguous evidence requires human review.
5. Executions may retain inputs/outputs. Use fictional aliases here; actual records belong in private authorized instances under appropriate access/retention. Do not enter real growers, clients, private documents, actual terms, artwork or personal data, private links, credentials or account data in a shared workflow.

## Configuration
scope version/scopeRef/effectiveAt/jobAlias/documentRevision/glossaryRevision/sourceLanguageAlias/targetLanguageAlias; expectedTerms termKey/termRowId/same scope/requirement required/optional/requirementRef; termReviews termKey/reviewId/same scope/outcome approved_match/mismatch/not_reviewed/evidenceRef/observedAt. Exact document and glossary revision/language pair, required logical keys remain denominator even missing admin. Optional absent excluded; unclassified separate. Observed approval is only supplied metadata.

## Worked synthetic result
A approved match, B recorded mismatch, C explicitly not reviewed, D missing admin held, E missing evidence held, F optional absent, EXTRA unknown. Reviewed coverage2/5=40%; matched coverage1/5=20%.

Inspect `results`, held reasons and `unclassified` records (unlinked or unknown identities), then `reviewRequired`. A matched record means supplied evidence conforms to the narrow check, not that evidence is authentic or complete. Empty or unresolved authoritative denominator is null rather than a zero or pass. Known logical keys and quantities are separate from unresolved raw observations; unclassified held records remain separate. Quantity results describe only supplied valid evidence, not actual accepted or outstanding stock. Unlinked or held rows require review. No action is taken.

## Scope and limits
Metadata-only arithmetic/evidence review over fictional aliases. No agriculture or food-safety advice, actual translation or linguistics claim, real client, actual artwork or approval, financial or legal advice, valuation, rights, marketplace, communication or external actions. Supplied evidence is not independently authenticated.

## Verification
Actual embedded Code nodes executed in isolated Node VM tests, with independently asserted fixtures, malformed/negative cases and topology checks. No installed n8n instance or native import/runtime verified; native compatibility remains unverified. Original code and SVG; no marketplace asset reuse.

[Official workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
