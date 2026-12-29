# Mixed orientation row strip bound audit

**Manual only • Synthetic starter • Inactive**

Abstract mixed row-strip bound under explicitly limited row counts.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope layoutAlias, revision, unit "mm", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope layoutAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
W,H,a,b whole positive≤10000 mm; g whole0..1000. cN=floor((W+g)/(a+g)), cR=floor((W+g)/(b+g)); YN=cN×min(6,floor((H+g)/(b+g))), YR=cR×min(6,floor((H+g)/(a+g))). Enumerate i≤min(6,floor((H+g)/(b+g))), force i0 if cN0; j=min(6,floor((H+g−i(b+g))/(a+g))), force j0 if cR0; maximize i*cN+j*cR, tie lowest i. Claim all5.

## Independent expected synthetic result and counterexample
100×100,60×35,g0 gives YN2,YR2,i1,j1,total3. Pure orientation max2 is not mixed maximum.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Fictional geometry only. No actual printing, cutting, machine settings or calibration, artwork, procurement, pricing or external actions.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
