# Quilt binding closed loop join length reconcile

**Manual only • Synthetic starter • Inactive**

Compare fictional closed-loop length arithmetic with open-chain diagnostic, perimeter and signed surplus. No actual cutting or assembly advice.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, actual design, fabrication, cutting, purchasing, equipment, scheduling, file or message nodes.
3. If import fails, recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional dimension/count records. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact unit metadata and integer bounds; no conversion or guessing.

## Configuration
scope projectAlias/dimensionRevision/unit mm/version/scopeRef/effectiveAt; loopRecords exactly one loopRowId/same scope/widthMm,heightMm1..10000/segmentCount1..1000/segmentLengthMm1..10000/overlapMm0..9999 < length/evidenceRef/observedAt; lengthClaims one claimId/same scope/claimedClosedNet positive≤1e7/claimedPerimeter1..40000/claimedSurplus−40000..1e7 independent evidenceRef/observedAt. Closed loop n joins; open-chain diagnostic n−1 joins, not substituted. Perimeter 2(W+H), surplus closedNet−perimeter; shortfall or claim mismatch held.

## Independent expected synthetic result and counterexample
W300 H200 perimeter1000, n5 length215 overlap15: closed net5×(215−15)=1000; open diagnostic1015, surplus0. Claim1015 as closed held; reducing segment length214 gives net995 short−5 even if claim exact.

Review reason, route and reviewRequired. Required record counts retained if administrative evidence missing. Invalid/ambiguous input held, no inferred zero or actual fit/capacity. Match is narrow supplied arithmetic, not material suitability or action.

## Limits
Synthetic record arithmetic only; no actual quilt patterns, copyrighted art, brands, cutting, construction, procurement, material advice, equipment control or external action. No service/access credentials or actual materials.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
