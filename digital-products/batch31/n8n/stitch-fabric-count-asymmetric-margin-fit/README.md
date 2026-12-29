# Stitch fabric count asymmetric margin fit

**Manual only • Synthetic starter • Inactive**

Compare supplied fictional rectangular measurement arithmetic, independent width/height and asymmetric margins. No patterns, physical cutting or fabric purchase advice.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file/document access, purchasing, scheduling, fabrication or message nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional arithmetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds; no inferred units or rounding policy.

## Configuration
scope projectAlias/chartRevision/version/scopeRef/effectiveAt; fitRecords exactly one fitRowId/chartEvidenceRef/pieceEvidenceRef distinct/same scope/widthStitches & heightStitches integer1..1000/threadsPerInch1..100/over exact1 or2/leftMm,rightMm,topMm,bottomMm whole0..1000/pieceWidthMm,pieceHeightMm 1..10000/observedAt. Base each axis ceil(stitches×over×254/(count×10)); add margins on that axis. Compare supplied piece dimensions independently; no rotation or cutting inference.

## Independent expected synthetic result and counterexample
100×60 stitches, 28 count, over2 → base ceil182mm×109mm, required232×149 with L20/R30/T10/B30. Piece231×150 headroom−1,+1, held. Area-only comparison could pass, but width axis fails. Piece232×149 exact matches.

Review reason, route and reviewRequired. Known demanded records retain required counts even if administrative evidence missing. Invalid/ambiguous input held, never inferred as zero, valid fit, actual capacity or approval. Match is narrow fictional arithmetic only, not material suitability or recommendation.

## Limits
Pure fictional record arithmetic; no actual protected patterns, images, brands or chart content, no cutting, shopping, assembly, physical feasibility, material selection or actual external actions. No account or service access.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
