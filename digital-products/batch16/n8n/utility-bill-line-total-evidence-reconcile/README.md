# Utility statement line total evidence reconcile

**Category:** Utility evidence records • **Manual only** • **Synthetic starter**

Compare authoritative declared statement total to signed verified component sums in one declared currency, only with complete required evidence. No tariff computation, dispute advice or payment.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance, use the editor workflow menu to import `workflow.json`. Keep inactive. Confirm Manual Trigger → Synthetic fixture (Code v2, JavaScript / Run Once for All Items) → Review (same mode).
2. Execute only the supplied synthetic fixture first. Compare terminal node JSON to the outcome below. There are no credential, API, file mutation, message, payment, scheduling or external request nodes.
3. If import fails, recreate those three built-in nodes and paste the two `jsCode` strings into the corresponding Code nodes. Connect in order. Verify the sample before adapting.
4. If adapting, replace the fixture object with a single private envelope that matches the following configuration. Explicit cutoff in ISO minute `YYYY-MM-DDTHH:MMZ` or signed offset, e.g. `2027-01-31T17:30+05:30`. Timestamps are normalized to UTC; no inferred locale or seconds. All IDs/references use exact nonblank trimmed text up to 80 characters. Every input array bounded to 10,000 rows. Use one reconciled snapshot and preserve evidence separately; ambiguous evidence requires human review.
5. Executions may retain inputs/outputs. Use fictional aliases here; actual records belong in private authorized instances under appropriate access/retention. Do not enter real household, donor or service account identifiers, addresses, financial details, private links, credentials or account data in a shared workflow.

## Configuration
scope version/scopeRef; statements statementKey/statementRowId/version/currency exact supported declared code USD/EUR/INR/GBP/CAD/AUD/JPY/CHF/statementRef/declaredTotal signed integer minor units/requiredKeys unique logical line keys nonempty/recordedAt; lines statementKey/lineKey/lineId/version/currency/evidenceRef/amount signed integer minor units/status verified_line/recordedAt. Amounts bounded to ±1e9 per line, zero explicitly valid. Missing admin ID for known required key held; unknown or repeated keys held. Difference = observed component sum minus declared total. No currency conversion or financial advice.

## Worked synthetic result
A sum900 equals declared900 incl signed -100 and explicit zero. B sum550 vs declared600 = -50 mismatch. C required ADJUST missing, component sum and difference null.

Inspect `results`, held reasons and `unclassified` records (unlinked or unknown identities), then `reviewRequired`. A matched record means supplied evidence conforms to the narrow check, not that evidence is authentic or complete. Empty or unresolved authoritative denominator is null rather than a zero or pass. Known logical keys and quantities are separate from unresolved raw observations; unclassified held records remain separate. Quantity results describe only supplied valid evidence, not actual accepted or outstanding stock. Unlinked or held rows require review. No action is taken.

## Scope and limits
Metadata-only arithmetic/evidence review over fictional aliases. No hazardous repair, compatibility or physical safety claim, actual service instruction, donor or beneficiary contact, actual inventory movement, valuation, tax or legal advice, tariff computation, financial advice or payment. Supplied evidence is not independently authenticated.

## Verification
Actual embedded Code nodes executed in isolated Node VM tests, with independently asserted fixtures, malformed/negative cases and topology checks. No installed n8n instance or native import/runtime verified; native compatibility remains unverified. Original code and SVG; no marketplace asset reuse.

[Official workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
