# Club three team bye round partition audit

**Manual only • Synthetic starter • Inactive**

Audit invented recreational round records as exact two-played plus one-bye partitions, no actual schedules, scores or official decisions.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, actual result service, scheduling, messages, wagers or decisions.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional recreational record aliases. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds, no inferred tie/result rule.

## Configuration
scope clubRecordAlias/recordRevision/version/scopeRef/effectiveAt/teamAliases exactly3 distinct; roundRecords exactly3 unique roundAlias/same scope/playedAliases array exactly2 distinct declared aliases/byeAlias sole remaining alias/byeScore and byeResult explicit null/evidenceRef/observedAt. Each round full partition; count each unordered played pair exactly once and each bye once. Missing/repeated pairs and byes separately. No score/result for bye.

## Independent expected synthetic result and counterexample
AB bye C, AC bye B, BC bye A: each pair once, each bye once, no missing/repeated. AB bye B invalid partition even if three round rows and played pair counts appear present.

Review reason, route and reviewRequired. Known required records retain required counts even missing administrative evidence. Invalid/ambiguous input held, no inferred score, rank or action. Match is only narrow supplied-record arithmetic, not official results or decisions.

## Limits
Original fictional recreational records only; no actual teams, people, official matches or schedules, predictions, bets, wagers, payouts, rankings or external actions. No services/credentials. No recommendation of actual rules.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
