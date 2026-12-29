# Stitch chart center half-cell parity

**Manual only • Synthetic starter • Inactive**

Audit doubled integer coordinate for a fictional grid center, distinguishing odd-axis midcell from even-axis boundary. No actual patterns or placement/cutting advice.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file/document access, purchasing, scheduling, fabrication or message nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional arithmetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds; no inferred units or rounding policy.

## Configuration
scope chartAlias/chartRevision/version/scopeRef/effectiveAt; centerRecords one centerRowId/chartEvidenceRef/centerEvidenceRef distinct/same scope/width,height 1..1000/x2 integer0..2W/y2 integer0..2H/observedAt. Boundary frame 0..W,0..H; center doubled coordinates exactly W,H. Odd width/height center midcell, even boundary. Signed offsets in doubled-coordinate units, no rounding or guessed cell.

## Independent expected synthetic result and counterexample
5×4 chart expected (x2,y2)=(5,4), x midpoint midcell, y boundary; supplied(5,4) matches. Truncated integer cell center(4,4) gives x offset−1 and held, despite near center.

Review reason, route and reviewRequired. Known demanded records retain required counts even if administrative evidence missing. Invalid/ambiguous input held, never inferred as zero, valid fit, actual capacity or approval. Match is narrow fictional arithmetic only, not material suitability or recommendation.

## Limits
Pure fictional record arithmetic; no actual protected patterns, images, brands or chart content, no cutting, shopping, assembly, physical feasibility, material selection or actual external actions. No account or service access.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
