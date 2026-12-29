# Word search exact occurrence audit

**Manual only • Synthetic starter • Inactive**

Enumerate all 48 in-bounds directed 3-cell paths on a fictional 4×4 uppercase grid; require one and only one target occurrence matching the claimed start and direction.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file access, scheduling, submissions, wagers or message nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional puzzle keys. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds and supplied alphabets only.

## Configuration
scope puzzleAlias/keyRevision/version/scopeRef/effectiveAt; keyRecords one keyRowId/same scope/gridEvidenceRef/claimEvidenceRef distinct/grid array of four uppercase A–Z row strings length4/target uppercase 3 letters first!=last/claimedRow,claimedCol 1..4/claimedDirection N NE E SE S SW W NW/observedAt. Enumerate 48 directed paths, including reverse directions. Exact one occurrence and claimed key required; zero/multiple held. No clue solving or copyrighted grid.

## Independent expected synthetic result and counterexample
CATX/XXXX/CATX/XXXX target CAT, claimed (1,1,E), 48 paths examined; matches at (1,1,E) and (3,1,E), count2; key itself matches but uniqueness false. Replace lower CATX with XXXX to get exact one. Mere claimed-path check falsely passes baseline.

Review reason, route and reviewRequired. Known required records are not silently discarded when administrative evidence missing. Invalid or ambiguous records held, no implicit zero or completion. Match only confirms the narrow supplied consistency rule; no claim of solving, puzzle uniqueness (other than the explicit word occurrence count), publication or rights.

## Limits
Original fictional puzzle metadata only; no actual copyrighted puzzle clues/solutions, parties, real records, services, accounts, wagering or gameplay outcomes. No external action, game recommendation or content fetch.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
