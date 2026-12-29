# Club semifinal final participant provenance

**Manual only • Synthetic starter • Inactive**

Reconcile fictional semifinal records to separately stated final participant slots by provenance. No actual scheduling, official progression or predictions.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, actual result service, scheduling, messages, wagers or decisions.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional recreational record aliases. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds, no inferred tie/result rule.

## Configuration
scope clubRecordAlias/recordRevision/version/scopeRef/effectiveAt/teamAliases exact four distinct, first two define semi1 participants, last two semi2; semifinals exactly two semiKey SEMI-1/SEMI-2/gameId/same scope/state complete/homeAlias,awayAlias distinct correct pair either orientation/homeScore,awayScore whole0..10000 unequal/evidenceRef/observedAt; finalRecords exactly one finalRecordId/same scope/slot1Alias,slot2Alias/evidenceRef/observedAt. Exact higher alias from semi1 to slot1, semi2 to slot2; tied/unknown held, no invented tie rule.

## Independent expected synthetic result and counterexample
A>B2–1 and D>C3–0 → higher aliases A,D; final A,D matches. A,C are both in original roster but C is wrong semi2 provenance, held. Tied semi held.

Review reason, route and reviewRequired. Known required records retain required counts even missing administrative evidence. Invalid/ambiguous input held, no inferred score, rank or action. Match is only narrow supplied-record arithmetic, not official results or decisions.

## Limits
Original fictional recreational records only; no actual teams, people, official matches or schedules, predictions, bets, wagers, payouts, rankings or external actions. No services/credentials. No recommendation of actual rules.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
