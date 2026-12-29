# Two rectangle overlap union area audit

**Manual only • Synthetic starter • Inactive**

Half-open rectangular area union inside a fictional frame.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope layoutAlias, revision, unit "mm", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope layoutAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
W,H positive whole≤10000 mm; exactly2 distinct rectAlias, coordinates0..10000 with x0<x1,y0<y1 and max<=W,H. iw=max(0,min(x1)−max(x0)), ih analogous, overlap=iw*ih, union=areaA+areaB−overlap, uncovered=W*H−union. Claim all5.

## Independent expected synthetic result and counterexample
100×100 frame, A(10,20,50,60), B(30,40,70,80) ->20,20,400,2800,7200. Summing areas3200 double counts.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Fictional geometry only. No actual printing, cutting, machine settings or calibration, artwork, procurement, pricing or external actions.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
