# Crossword shared-start number audit

**Manual only • Synthetic starter • Inactive**

Audit three fictional crossword entries: rank distinct starting grid cells, not entry rows. No actual puzzle solving, copyrighted puzzle, or clue text.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file access, scheduling, submissions, wagers or message nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional puzzle keys. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds and supplied alphabets only.

## Configuration
scope puzzleAlias/keyRevision/version/scopeRef/effectiveAt; entries exactly three with entryId/row,col integer1..10/direction A or D/claimedNumber integer1..100/same scope/evidenceRef/observedAt. Unique entry and evidence IDs, one entry per direction at a start. Sort distinct (row,col) row-major, number rank1..N. Across/down sharing a start share its number. Duplicate same-direction invalid, malformed/partial group held.

## Independent expected synthetic result and counterexample
(1,1,A),(1,1,D),(2,1,A) distinct starts2 and expected numbers1,1,2 match. A row-by-row 1,2,3 number assignment would incorrectly call separate entries unique and hold two claims under shared-start rule.

Review reason, route and reviewRequired. Known required records are not silently discarded when administrative evidence missing. Invalid or ambiguous records held, no implicit zero or completion. Match only confirms the narrow supplied consistency rule; no claim of solving, puzzle uniqueness (other than the explicit word occurrence count), publication or rights.

## Limits
Original fictional puzzle metadata only; no actual copyrighted puzzle clues/solutions, parties, real records, services, accounts, wagering or gameplay outcomes. No external action, game recommendation or content fetch.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
