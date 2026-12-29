# Periodic slot complete play window audit

**Manual only • Synthetic starter • Inactive**

Count only complete hypothetical periodic slots wholly contained in the declared half-open window.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope scheduleAlias, revision, unit "s", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope scheduleAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
epoch,offset,start,end whole0..1000000 s, cycle,duration positive; start<end; offset+duration<=cycle. k>=0, kMin=max(0,ceil((start−epoch−offset)/cycle)), kMax=floor((end−duration−epoch−offset)/cycle). Count=max(0,kMax−kMin+1); first/last null for zero. Claims count,first,last exact.

## Independent expected synthetic result and counterexample
[17,137) includes 70 only; start130 finishes138 and is excluded. End138 includes both70/130. Counting starts alone incorrectly gives2.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Fictional signage metadata only. No actual advertisements, devices, scheduling, audience monitoring, financial claims, playback evidence, or external action.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
