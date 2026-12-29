# Crossword intersection letter audit

**Manual only • Synthetic starter • Inactive**

Compare two invented letter strings laid across and down at supplied origins; calculate actual crossing offsets, no clue solving or copyrighted puzzle reproduction.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file access, scheduling, submissions, wagers or message nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional puzzle keys. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds and supplied alphabets only.

## Configuration
scope puzzleAlias/keyRevision/version/scopeRef/effectiveAt; entryPairs exactly one pairRowId/acrossEvidenceRef/downEvidenceRef distinct/same scope/across and down uppercase A–Z letters2..8/acrossRow,acrossCol,downRow,downCol integers1..10/observedAt. Full endpoints inside 10×10; actual crossing requires across row within down span and down column within across span. Output crossing coordinate and zero-based offsets + letters; compare exact letters only.

## Independent expected synthetic result and counterexample
CAT at across(2,1), ART at down(1,2): true crossing (2,2), offsets1 and1, letters A vs R mismatch held. Replace down ART with BAT, letters A/A match. A mere geometric intersection check falsely passes baseline.

Review reason, route and reviewRequired. Known required records are not silently discarded when administrative evidence missing. Invalid or ambiguous records held, no implicit zero or completion. Match only confirms the narrow supplied consistency rule; no claim of solving, puzzle uniqueness (other than the explicit word occurrence count), publication or rights.

## Limits
Original fictional puzzle metadata only; no actual copyrighted puzzle clues/solutions, parties, real records, services, accounts, wagering or gameplay outcomes. No external action, game recommendation or content fetch.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
