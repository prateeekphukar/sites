# Volume interval threshold audit

**Manual only • Synthetic starter • Inactive**

Inclusive dimension bounds and exact volume threshold classification.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope parcelGroup, revision, unit "mm", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope parcelGroup/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
aLo,bLo,cLo,aHi,bHi,cHi positive whole mm≤10000 with lo≤hi per axis; threshold positive integer≤10^12 mm³. min/max products; BELOW if max<T; AT_OR_ABOVE if min>=T; otherwise STRADDLES. Claims all3.

## Independent expected synthetic result and counterexample
10×20×30=6000, 11×21×31=7161; threshold7000 STRADDLES. At T=7161 still STRADDLES, at T=6000 AT_OR_ABOVE, at7162 BELOW.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Fictional parcel metadata arithmetic only. No actual carrier rates, rules, fees, shipping, disputes, packing, addresses, bookings or external action.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
