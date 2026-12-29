# Sorted snapshot axis delta audit

**Manual only • Synthetic starter • Inactive**

Compare sorted paired axis measurements independent of ordering.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope parcelGroup, revision, unit "mm", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope parcelGroup/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
records one declared distinct snapshotA/snapshotB aliases and tolerance whole0..10000 mm; snapshots exactly2 distinct snapshotAlias linked to declaration with independent evidence; a,b,c positive whole mm≤10000. Sort both triples ascending, absolute paired deltas, max and tolerance flag. Claim all5.

## Independent expected synthetic result and counterexample
100,200,300 vs302,199,101 sorted pair differences1,1,2; max2 passes tolerance2. Comparing positional axes produces202,1,199, wrong.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Fictional parcel metadata arithmetic only. No actual carrier rates, rules, fees, shipping, disputes, packing, addresses, bookings or external action.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
