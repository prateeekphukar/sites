# Mini Sudoku supplied key consistency audit

**Manual only • Synthetic starter • Inactive**

Check supplied fictional 4×4 numeric clue grid and answer key for row, column, 2×2 box and clue consistency. No solving, uniqueness proof or actual puzzle content.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file access, scheduling, submissions, wagers or message nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional puzzle keys. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds and supplied alphabets only.

## Configuration
scope puzzleAlias/keyRevision/version/scopeRef/effectiveAt; keyRecords one keyRowId/same scope/clueEvidenceRef/solutionEvidenceRef distinct/clues exact 4×4 integers0..4 (0 blank)/solution exact 4×4 integers1..4/observedAt. Each row, column, box must contain exactly 1..4; explicit nonzero clues equal key. Return per-row/column/box and mismatched clue coordinates. No uniqueness or solving claim.

## Independent expected synthetic result and counterexample
Latin grid1234/2341/3412/4123 has four valid rows and columns but 0 valid 2×2 boxes; held despite matching the supplied common clues. Key1234/3412/2143/4321 passes 4 rows/4 columns/4 boxes and compatible clues. Row/column-only check misses boxes.

Review reason, route and reviewRequired. Known required records are not silently discarded when administrative evidence missing. Invalid or ambiguous records held, no implicit zero or completion. Match only confirms the narrow supplied consistency rule; no claim of solving, puzzle uniqueness (other than the explicit word occurrence count), publication or rights.

## Limits
Original fictional puzzle metadata only; no actual copyrighted puzzle clues/solutions, parties, real records, services, accounts, wagering or gameplay outcomes. No external action, game recommendation or content fetch.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
