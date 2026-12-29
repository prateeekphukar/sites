# Restore sample verification evidence coverage

**Category:** Synthetic backup records • **Manual only** • **Synthetic starter**

Compare user-entered synthetic sample evidence counts and opaque verification labels against declared sample set. No files opened, hashing, backup, restore or recoverability assessment.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance, use the editor workflow menu to import `workflow.json`. Keep inactive. Confirm Manual Trigger → Synthetic fixture (Code v2, JavaScript / Run Once for All Items) → Review (same mode).
2. Execute only the supplied synthetic fixture first. Compare terminal node JSON to the outcome below. There are no credential, API, file mutation, message, payment, scheduling or external request nodes.
3. If import fails, recreate those three built-in nodes and paste the two `jsCode` strings into the corresponding Code nodes. Connect in order. Verify the sample before adapting.
4. If adapting, replace the fixture object with a single private envelope that matches the following configuration. Explicit cutoff in ISO minute `YYYY-MM-DDTHH:MMZ` or signed offset, e.g. `2027-01-31T17:30+05:30`. Timestamps are normalized to UTC; no inferred locale or seconds. Each scope also declares effectiveAt with explicit offset, no later than cutoff; stale evidence before this time is held. All IDs/references use exact nonblank trimmed text up to 80 characters. Every input array bounded to 10,000 rows. Use one reconciled snapshot and preserve evidence separately; ambiguous evidence requires human review.
5. Executions may retain inputs/outputs. Use fictional aliases here; actual records belong in private authorized instances under appropriate access/retention. Do not enter real people, account identifiers, filesystem paths, backup data, credentials, designs or production settings, private links, credentials or account data in a shared workflow.

## Configuration
scope version/scopeRef/effectiveAt/runAlias/runRevision/snapshotAlias; expectedSamples objectAlias/sampleRowId/same scope/byteCount nonnegative safe integer/fingerprintLabel synthetic opaque label (not digest)/requirementRef; sampleRecords objectAlias/recordId/same scope/state retrieved/not_retrieved/byteCount nonnegative safe integer and fingerprintLabel when retrieved, both null otherwise/evidenceRef/observedAt. Exact label comparison only, no digest generation. Explicit zero not missing. Known required sample counted missing admin; unknown separate. No actual restore or security/recoverability assurance.

## Worked synthetic result
A explicit zero bytes and label exact; B fingerprint label mismatch; C explicitly not retrieved (count/label null); D known sample missing admin held; E missing, EXTRA unknown. 1/5 exact matches=20%.

Inspect `results`, held reasons and `unclassified` records (unlinked or unknown identities), then `reviewRequired`. A matched record means supplied evidence conforms to the narrow check, not that evidence is authentic or complete. Empty or unresolved authoritative denominator is null rather than a zero or pass. Known logical keys and quantities are separate from unresolved raw observations; unclassified held records remain separate. Quantity results describe only supplied valid evidence, not actual accepted or outstanding stock. Unlinked or held rows require review. No action is taken.

## Scope and limits
Metadata-only arithmetic/evidence review over fictional aliases. No design or technical fabrication, printer or kiln settings, machinery control, real items or people, food-use or chemistry advice, actual files, backups, restore, credentials, security or compliance assurances, or external actions. Supplied evidence is not independently authenticated.

## Verification
Actual embedded Code nodes executed in isolated Node VM tests, with independently asserted fixtures, malformed/negative cases and topology checks. No installed n8n instance or native import/runtime verified; native compatibility remains unverified. Original code and SVG; no marketplace asset reuse.

[Official workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
