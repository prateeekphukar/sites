# Quilt backing panel join overlap axis audit

**Manual only • Synthetic starter • Inactive**

Compare fictional three-panel overlap arithmetic and independent target axes; no actual materials, cutting or assembly.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, actual design, fabrication, cutting, purchasing, equipment, scheduling, file or message nodes.
3. If import fails, recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional dimension/count records. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact unit metadata and integer bounds; no conversion or guessing.

## Configuration
scope projectAlias/dimensionRevision/unit mm/version/scopeRef/effectiveAt; panelRecords exactly3 distinct panelAlias/ordinal permutation1..3/same scope/widthMm,heightMm1..10000/evidenceRef/observedAt; joinRecords exactly2 distinct joinAlias/joinNumber1,2/same scope/leftPanelAlias,rightPanelAlias exact adjacent order/overlapMm whole0..9999 each <both adjacent widths, sum<middle width/evidenceRef/observedAt; targetRecords exactly one targetRowId/targetWidthMm1..30000,targetHeightMm1..10000/same scope/evidenceRef/observedAt; dimensionClaims one claimId/claimedWidthMm,claimedHeightMm within same bounds/same scope/evidenceRef/observedAt. All refs distinct. Net width=sum three widths−two overlaps; net height=min three heights. Both claims and both target axes must pass.

## Independent expected synthetic result and counterexample
Widths500+400+300 minus20+30=1150; heights900,920,910 min900. Claims1150×900 and target1150×900 match. Sum width1200 or using max height920 wrong. Larger area cannot offset narrower axis.

Review reason, route and reviewRequired. Required record counts retained if administrative evidence missing. Invalid/ambiguous input held, no inferred zero or actual fit/capacity. Match is narrow supplied arithmetic, not material suitability or action.

## Limits
Synthetic record arithmetic only; no actual quilt patterns, copyrighted art, brands, cutting, construction, procurement, material advice, equipment control or external action. No service/access credentials or actual materials.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
