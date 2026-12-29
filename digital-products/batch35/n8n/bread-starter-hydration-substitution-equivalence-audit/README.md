# Starter hydration substitution equivalence audit

**Manual only • Synthetic starter • Inactive**

Independent mass and added-water equivalence for fictional records.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope batchAlias, revision, unit "g", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope batchAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole gram quantities 0..1,000,000 unless positive required; rates whole basis points, not decimal percentages. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
oldMass positive grams, oldHydrationBp/newHydrationBp 0..50000, oldAddedWater nonnegative grams; claims newMass/newAddedWater.

## Independent expected synthetic result and counterexample
170×10000/17000=100 flour, oldWater70; newWater100, newMass200, newAddedWater270. Keeping old added-water300 fails even if new starter mass correct.

Review metrics, claimsMatch, route, reason and reviewRequired. Invalid arithmetic holds with null metrics or a diagnostic negative residual. A match means only supplied fictional record arithmetic is consistent.

## Limits
No actual recipes, food safety, health, feeding or timing guidance, shopping, orders, actual production or external actions. Synthetic metadata and arithmetic only.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
