# Tabletop play session record reconcile

**Category:** Non-gambling game metadata • **Manual only** • **Synthetic starter**

Reconcile synthetic non-gambling tabletop session record and expected participant aliases to observed participation evidence. No real game titles/rules, identities, outcomes or stakes.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance, use the editor workflow menu to import `workflow.json`. Keep inactive. Confirm Manual Trigger → Synthetic fixture (Code v2, JavaScript / Run Once for All Items) → Review (same mode).
2. Execute only the supplied synthetic fixture first. Compare terminal node JSON to the outcome below. There are no credential, API, file mutation, message, payment, scheduling or external request nodes.
3. If import fails, recreate those three built-in nodes and paste the two `jsCode` strings into the corresponding Code nodes. Connect in order. Verify the sample before adapting.
4. If adapting, replace the fixture object with a single private envelope that matches the following configuration. Explicit cutoff in ISO minute `YYYY-MM-DDTHH:MMZ` or signed offset, e.g. `2027-01-31T17:30+05:30`. Timestamps are normalized to UTC; no inferred locale or seconds. All IDs/references use exact nonblank trimmed text up to 80 characters. Every input array bounded to 10,000 rows. Use one reconciled snapshot and preserve evidence separately; ambiguous evidence requires human review.
5. Executions may retain inputs/outputs. Use fictional aliases here; actual records belong in private authorized instances under appropriate access/retention. Do not enter real performers, listeners, participant or account identifiers, audio, transcripts, private details, private links, credentials or account data in a shared workflow.

## Configuration
scope sessionAlias/gameAlias/editionAlias/version/scopeRef/sessionAt ISO minute; expectedParticipants participantAlias/participantRowId/same scope/requirementRef; participation participantAlias/recordId/same scope/status participated/not_participated/evidenceRef/observedAt; sessionRecords exactly one with sessionRowId/same scope/evidenceRef/observedAt/durationMinutes nonnegative integer/completionState complete/incomplete/cancelled/reportedParticipantCount nonnegative integer. Observations at/after session date through cutoff. Distinct known participant denominator retains missing admin; absent is explicit. Count difference observed known participants minus reported, only complete logical evidence.

## Worked synthetic result
P-A participated, P-B explicitly absent, P-C missing, P-D missing admin held, P-EXTRA unclassified. Known1/4 participated, 25%; zero duration explicitly recorded; session count difference null because required evidence incomplete.

Inspect `results`, held reasons and `unclassified` records (unlinked or unknown identities), then `reviewRequired`. A matched record means supplied evidence conforms to the narrow check, not that evidence is authentic or complete. Empty or unresolved authoritative denominator is null rather than a zero or pass. Known logical keys and quantities are separate from unresolved raw observations; unclassified held records remain separate. Quantity results describe only supplied valid evidence, not actual accepted or outstanding stock. Unlinked or held rows require review. No action is taken.

## Scope and limits
Metadata-only arithmetic/evidence review over fictional aliases. No audio, music, notation, lyrics, actual song or program content, podcast publication, game rules, betting, gambling, ranks, payouts, real identities or external actions. Supplied evidence is not independently authenticated.

## Verification
Actual embedded Code nodes executed in isolated Node VM tests, with independently asserted fixtures, malformed/negative cases and topology checks. No installed n8n instance or native import/runtime verified; native compatibility remains unverified. Original code and SVG; no marketplace asset reuse.

[Official workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
