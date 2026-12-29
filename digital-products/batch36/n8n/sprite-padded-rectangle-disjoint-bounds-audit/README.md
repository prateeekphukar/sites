# Sprite padded rectangle disjoint bounds audit

**Manual only • Synthetic starter • Inactive**

Two padded half-open rectangles compared independently to declared bounds and overlap.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope assetAlias, revision, unit "px", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope assetAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
atlasW/H positive ≤10000; rectangles exactly2 distinct rectAlias, x,y,p whole0..10000, w,h positive. Expand each by p on four sides. Both inside atlas; intersection area=max(0,min right−max left)×max(0,min bottom−max top). Claims ordered aAlias/bAlias,aInside/bInside booleans,overlapArea.

## Independent expected synthetic result and counterexample
64×32 A(2,2,16,12,p2), B(22,2,16,12,p2) touch padded boundaries, area0. Bx21 overlap16; unpadded disjoint but held.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Fictional geometry and duration metadata only. No actual sprites, copyrighted images, media, game engine operations, image transformations, or external actions.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
