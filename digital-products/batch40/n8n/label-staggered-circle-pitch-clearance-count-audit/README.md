# Staggered circle pitch clearance count audit

**Manual only • Synthetic starter • Inactive**

Compare supplied abstract staggered rows only under declared clearance conditions.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope layoutAlias, revision, unit "mm", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope layoutAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
W,H,d,p,v positive whole≤10000 mm; g0..1000, o0..p−1. Require p>=d+g, min(o,p−o)^2+v^2>=(d+g)^2, 2v>=d+g. A=0 if W<d else floor((W−d)/p)+1; B analogous subtract o; R=0 if H<d else floor((H−d)/v)+1; total=A ceil(R/2)+B floor(R/2). Claim all4.

## Independent expected synthetic result and counterexample
100,100,d20,g0,p20,v18,o10 gives5,4,5,23. Uniform A×R=25 ignores stagger. Invalid clearance held.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Fictional geometry only. No actual printing, cutting, machine settings or calibration, artwork, procurement, pricing or external actions.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
