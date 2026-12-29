# Stitch chart page rectangular overlap union

**Manual only • Synthetic starter • Inactive**

Compare synthetic inclusive grid rectangle coverage and independently claimed union; no chart image/pattern or pagination action.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file/document access, purchasing, scheduling, fabrication or message nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional arithmetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds; no inferred units or rounding policy.

## Configuration
scope chartAlias/chartRevision/version/scopeRef/effectiveAt; chartRecords exactly one chartRowId/chartEvidenceRef/same scope/width,height integers1..1000/claimedUnion integer0..1e6/observedAt; rectangles exactly two pageAlias distinct/same scope/x1,x2 within1..width/y1,y2 within1..height, ordered/evidenceRef/observedAt. Inclusive area (x2−x1+1)(y2−y1+1), overlap clipped inclusive intersection, union area sum minus overlap, uncovered chart area minus union. Claimed match and full coverage separate; gap held even accurate claimed partial union. No actual chart content.

## Independent expected synthetic result and counterexample
10×4 chart, page A [1..6,1..4] and B[5..10,1..4]: areas24+24, intersection8, union40, uncovered0, claimed40 matches. B y2..4 gives area18, intersection6, union36, gap4. Even correct claimed36 is not full coverage.

Review reason, route and reviewRequired. Known demanded records retain required counts even if administrative evidence missing. Invalid/ambiguous input held, never inferred as zero, valid fit, actual capacity or approval. Match is narrow fictional arithmetic only, not material suitability or recommendation.

## Limits
Pure fictional record arithmetic; no actual protected patterns, images, brands or chart content, no cutting, shopping, assembly, physical feasibility, material selection or actual external actions. No account or service access.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
