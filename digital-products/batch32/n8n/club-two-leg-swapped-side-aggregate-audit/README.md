# Club two-leg swapped-side aggregate audit

**Manual only • Synthetic starter • Inactive**

Compare two complete fictional recreational score records with sides swapped. Sum by stable alias, not home/away column; no official result, prediction, wagering or action.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, actual result service, scheduling, messages, wagers or decisions.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional recreational record aliases. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds, no inferred tie/result rule.

## Configuration
scope clubRecordAlias/recordRevision/version/scopeRef/effectiveAt/teamAliases exactly two distinct; games exactly two gameId/same scope/homeAlias/awayAlias distinct declared teams/homeScore and awayScore integer0..10000/state complete/evidenceRef/observedAt. Roles must swap between games. aggregateClaims exactly two claimId/teamAlias/claimedTotal integer0..20000/same scope/evidenceRef/observedAt; compare by identity. Higher alias only unequal valid aggregate; tie unresolved, no tie rule.

## Independent expected synthetic result and counterexample
A home1 B away2, B home0 A away3 → totals A4/B2; raw columns1/5 wrong. Claims4/2 match. Equal aggregates e.g. first1–0 and second1–0 yield A1/B1 unresolved, no higher alias.

Review reason, route and reviewRequired. Known required records retain required counts even missing administrative evidence. Invalid/ambiguous input held, no inferred score, rank or action. Match is only narrow supplied-record arithmetic, not official results or decisions.

## Limits
Original fictional recreational records only; no actual teams, people, official matches or schedules, predictions, bets, wagers, payouts, rankings or external actions. No services/credentials. No recommendation of actual rules.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
