# Counter generation reset delta audit

**Manual only • Synthetic starter • Inactive**

Distinguish same generation monotonic count from independent reset evidence.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope scheduleAlias, revision, unit "count", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope scheduleAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
records exactly2 same counterAlias, generation aliases, value whole0..1000000; strictly ordered times. Same generation no reset, later>=earlier, pre=later−earlier post0. Different generation requires one distinct linked reset between observation times, same alias/fromGeneration/toGeneration/fromRecordId/toRecordId, terminal/opening whole0..1000000; terminal>=earlier and later>=opening. pre=terminal−earlier,post=later−opening. Compare both and total.

## Independent expected synthetic result and counterexample
Old100 terminal130 opening0 new20 gives30/20/50; naive later−earlier −80 wrong. Same generation100→120 without reset gives20/0/20.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Fictional signage metadata only. No actual advertisements, devices, scheduling, audience monitoring, financial claims, playback evidence, or external action.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
