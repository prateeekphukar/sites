# Parent child gross aggregation audit

**Manual only • Synthetic starter • Inactive**

Parent totals versus inclusive children without double-counting.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope parcelGroup, revision, unit "g", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope parcelGroup/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
records exactly2 parent aliases with roles A/B, children exactly4 distinct aliases, two linked per parent, all six aliases distinct, mass positive whole g≤1000000; each parent≥own child sum. residual per parent; parentOnly sum parents; mixed parentOnly+all children; doubleCount=mixed−parentOnly. Claim aliases and all5 metrics.

## Independent expected synthetic result and counterexample
1000 and800 parents; children300+400 and200+300; residual300/300, parentOnly1800, mixed3000, doubleCount1200. Claim parentOnly3000 fails.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Fictional parcel metadata arithmetic only. No actual carrier rates, rules, fees, shipping, disputes, packing, addresses, bookings or external action.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
