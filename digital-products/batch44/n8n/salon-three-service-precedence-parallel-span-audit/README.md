# Three service precedence parallel span audit

**Manual only • Synthetic starter • Inactive**

Abstract precedence and parallel elapsed span, no real service duration advice.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope caseAlias, revision, unit "min", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope caseAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Literal identifiers 1–80 characters, initial alphanumeric, remainder alphanumeric/underscore/hyphen; wildcard/blank rejected. Arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
start whole0..1000000; precedence literal A-before-B; phases exactly A/B/C, positive whole duration≤1000000, C resourceAlias distinct from A/B. Observations independent rows Aend,Bstart,Bend,Cend. Aend=start+A, Bstart=Aend, Bend=Bstart+B,Cend=start+C; elapsed=max ends−start,sum=A+B+C,overlap=sum−elapsed. Claims elapsed,sum,overlap.

## Independent expected synthetic result and counterexample
s10 A20 B35 C40 ->Aend30,Bstart30,Bend65,Cend50,elapsed55,sum95,overlap40. Bstart29 held.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Synthetic metadata only. No actual service, chemical or health duration advice, actual clients/staff/calendars, real booking, actions, network, credentials or activation.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
