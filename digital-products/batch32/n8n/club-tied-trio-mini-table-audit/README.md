# Club tied trio mini table audit

**Manual only • Synthetic starter • Inactive**

Compute a fictional tied trio mini table using only supplied internal matches and explicit 3/1/0 arithmetic, no official ranking or prediction.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, actual result service, scheduling, messages, wagers or decisions.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional recreational record aliases. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds, no inferred tie/result rule.

## Configuration
scope clubRecordAlias/recordRevision/version/scopeRef/effectiveAt/teamAliases three distinct/miniRule exact FICTIONAL_3_1_0; overallRecords exactly3 unique teamAlias/recordId/overallPoints0..10000 equal across all/same scope/evidenceRef/observedAt; games exactly3 complete unique gameId, homeAlias/awayAlias explicit orientation distinct declared aliases, integer scores0..10000, each unordered pair once/evidenceRef/observedAt; miniClaims exactly3 teamAlias/claimId/claimedPoints0..6/claimedDiff −20000..20000/same scope/evidenceRef/observedAt. Compute per-alias fictional win3 draw1 loss0 and goals for/against/difference. No final ranking.

## Independent expected synthetic result and counterexample
A>B3–0, B>C2–0, C>A1–0: all mini pts3; A for3 against1 diff+2; B for2 against3 diff−1; C for1 against2 diff−1. Equal points alone do not establish identical mini-table differences; no tie-break.

Review reason, route and reviewRequired. Known required records retain required counts even missing administrative evidence. Invalid/ambiguous input held, no inferred score, rank or action. Match is only narrow supplied-record arithmetic, not official results or decisions.

## Limits
Original fictional recreational records only; no actual teams, people, official matches or schedules, predictions, bets, wagers, payouts, rankings or external actions. No services/credentials. No recommendation of actual rules.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
