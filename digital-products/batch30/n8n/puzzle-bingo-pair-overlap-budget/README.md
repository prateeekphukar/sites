# Educational bingo pair overlap budget

**Manual only • Synthetic starter • Inactive**

Compare two synthetic educational non-gambling 3×3 card token sets with literal FREE center excluded from counts. No wagers, outcomes, rankings or payouts.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file access, scheduling, submissions, wagers or message nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional puzzle keys. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds and supplied alphabets only.

## Configuration
scope puzzleAlias/keyRevision/version/scopeRef/effectiveAt; cardPairs exactly one pairRowId/same scope/overlapCap integer0..8/observedAt/cards exactly two, each cardAlias/evidenceRef distinct/center literal FREE/tokens array exactly eight unique uppercase aliases matching A–Z followed by up to15 A–Z,0–9,underscore, token FREE forbidden. Center excluded. Count intersection of eight-token sets, headroom cap−overlap. No generated cards or wagering.

## Independent expected synthetic result and counterexample
Card A A–H, B A–F,I,J; both internally valid, overlap6 (A–F), cap5 gives headroom−1 held. Cap6 gives headroom0 matched. Independent card uniqueness misses the pair budget.

Review reason, route and reviewRequired. Known required records are not silently discarded when administrative evidence missing. Invalid or ambiguous records held, no implicit zero or completion. Match only confirms the narrow supplied consistency rule; no claim of solving, puzzle uniqueness (other than the explicit word occurrence count), publication or rights.

## Limits
Original fictional puzzle metadata only; no actual copyrighted puzzle clues/solutions, parties, real records, services, accounts, wagering or gameplay outcomes. No external action, game recommendation or content fetch.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
