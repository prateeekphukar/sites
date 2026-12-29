# Two anchor translation consistency audit

**Manual only • Synthetic starter • Inactive**

Compare independent signed displacement vectors at two distinct abstract points.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope layoutAlias, revision, unit "mm", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope layoutAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
W,H positive whole≤10000 mm, tolerance0..10000; anchors exactly2 distinct anchorAlias roles A/B, source sx/sy and observed ox/oy inside inclusive frame 0..W/H; source points distinct and observed points distinct. dx=ox−sx, dy=oy−sy, maxDifference=max(abs(dxA−dxB),abs(dyA−dyB)), within<=tolerance. Claim all6; false held.

## Independent expected synthetic result and counterexample
(10,10)→(15,13),(80,50)→(84,54) ->5,3,4,4,1,true at1. Checking only first anchor insufficient.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Fictional geometry only. No actual printing, cutting, machine settings or calibration, artwork, procurement, pricing or external actions.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
