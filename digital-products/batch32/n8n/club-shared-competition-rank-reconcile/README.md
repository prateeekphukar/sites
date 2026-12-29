# Club shared competition rank reconcile

**Manual only • Synthetic starter • Inactive**

Reconcile fictional competition rank claims using explicitly declared lexicographic record arithmetic with ties, not official ranking policy or recommendation.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, actual result service, scheduling, messages, wagers or decisions.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional recreational record aliases. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds, no inferred tie/result rule.

## Configuration
scope clubRecordAlias/recordRevision/version/scopeRef/effectiveAt; teamRecords exactly four distinct teamAlias/recordId/same scope/points,for,against whole0..10000/claimedRank1..4/evidenceRef/observedAt. diff=for−against, compare lex(points,diff,for), descending. Rank = 1 + count strictly higher tuple; exact equality shares rank and skips next ordinal. No additional tie rule.

## Independent expected synthetic result and counterexample
A/B 8 pts for10 against5, C8 pts for9 against4, D7 pts for15 against1. Derived diff5,5,5,14; ranks1,1,3,4. Ordinal1,2,3,4 claim holds B despite same tuple.

Review reason, route and reviewRequired. Known required records retain required counts even missing administrative evidence. Invalid/ambiguous input held, no inferred score, rank or action. Match is only narrow supplied-record arithmetic, not official results or decisions.

## Limits
Original fictional recreational records only; no actual teams, people, official matches or schedules, predictions, bets, wagers, payouts, rankings or external actions. No services/credentials. No recommendation of actual rules.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
