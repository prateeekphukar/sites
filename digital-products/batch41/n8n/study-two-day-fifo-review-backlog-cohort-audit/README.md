# Two day FIFO review backlog cohort audit

**Manual only • Synthetic starter • Inactive**

Compare fictional FIFO cohort count records, no real scheduling.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope planAlias, revision, unit "count", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope planAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
opening0..1000000 and cohortAlias; days exactly2 distinct dayAlias and day1/2, arrivals/capacity0..1000000. Day1 old then arrivals1; day2 remaining old then arrivals1 then arrivals2. Unused capacity never carries. Claim all7 remainder/end/unused metrics.

## Independent expected synthetic result and counterexample
6,5,4,8,5 ->0,0,2,3,2,0,0. Opening1 A1=1 A2=6 C1=5 C2=2 ->0,0,4,0,4,3,0.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Synthetic review metadata only. No real schedules, notifications, grades, academic predictions, personal/student data, study advice or external actions.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
