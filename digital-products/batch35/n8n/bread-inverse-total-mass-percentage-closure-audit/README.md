# Inverse total mass percentage closure audit

**Manual only • Synthetic starter • Inactive**

Inverse component decomposition with exact integer closure.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope batchAlias, revision, unit "g", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope batchAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole gram quantities 0..1,000,000 unless positive required; rates whole basis points, not decimal percentages. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
mass positive grams; hydrationBp/saltBp/extraBp 0..50000; claims flour/water/salt/extra/sum. Compute flour mass×10000/(10000+all rates); each other component flour×rate/10000. Fractions held.

## Independent expected synthetic result and counterexample
1800/1.8=1000 flour, water700 salt20 extra80 sum1800. 999+701+20+80 totals1800 but wrong allocation.

Review metrics, claimsMatch, route, reason and reviewRequired. Invalid arithmetic holds with null metrics or a diagnostic negative residual. A match means only supplied fictional record arithmetic is consistent.

## Limits
No actual recipes, food safety, health, feeding or timing guidance, shopping, orders, actual production or external actions. Synthetic metadata and arithmetic only.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
