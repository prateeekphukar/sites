# Three phase staff vs station occupancy audit

**Manual only • Synthetic starter • Inactive**

Fictional phase record arithmetic, explicit gap release only.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope caseAlias, revision, unit "min", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope caseAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Literal identifiers 1–80 characters, initial alphanumeric, remainder alphanumeric/underscore/hyphen; wildcard/blank rejected. Arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
start whole0..1000000; releaseGap boolean; phases exactly A,G,F,C distinct independent rows, durations whole≤1000000, G can zero, others positive. gap start=start+A, end gap start+G, station=A+G+F+C, released=G if declared else0, staff=station−released, end=start+station. Compare all6 claims.

## Independent expected synthetic result and counterexample
10,15,30,10,5 release true ->gap25..55,end70,station60,staff30,released30. Treating staff as station fails.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Synthetic metadata only. No actual service, chemical or health duration advice, actual clients/staff/calendars, real booking, actions, network, credentials or activation.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
