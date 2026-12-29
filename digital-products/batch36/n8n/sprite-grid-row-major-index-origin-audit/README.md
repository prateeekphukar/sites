# Sprite grid row-major index origin audit

**Manual only • Synthetic starter • Inactive**

Complete-cell capacity and zero-based row-major origin.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope assetAlias, revision, unit "px", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope assetAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
width,height,cellW,cellH positive ≤10000; left,right,top,bottom,gapX,gapY,index whole 0..100000000. Require usable width/height >= cell extent. cols=floor((usableW+gapX)/(cellW+gapX)), rows analogous; index<capacity. row=floor(index/cols), col=index mod cols; origin margin+index axis stride. Claim all seven metrics.

## Independent expected synthetic result and counterexample
70×54 grid: cols3 rows3 capacity9; index5 row1 col2 origin(36,15). Capacity-only correct but origin(34,15) held.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Fictional geometry and duration metadata only. No actual sprites, copyrighted images, media, game engine operations, image transformations, or external actions.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
