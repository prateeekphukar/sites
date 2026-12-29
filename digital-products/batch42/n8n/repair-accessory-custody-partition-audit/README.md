# Accessory custody partition audit

**Manual only • Synthetic starter • Inactive**

Reconcile fictional custody counts separately by accessory alias.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope jobAlias, revision, unit "count", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope jobAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Literal identifiers 1–80 characters, initial alphanumeric, remainder alphanumeric/underscore/hyphen; wildcard/blank rejected. Arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
records one scope marker; accessories exactly3 distinct accessoryAlias, intake/returned/retained/outstanding integers0..1000000; retained>0 requires distinct documented retentionRef not reusing row evidence. Delta=intake−returned−retained−outstanding; unaccounted=sum positive deltas, excess=sum negative magnitudes. Claims exact three keyed deltas and both totals. Any discrepancy held.

## Independent expected synthetic result and counterexample
5=3+1+1,3=3+0+0,2=0+0+2. All deltas0. A shortage1 and B excess1 cannot net; held.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Synthetic counter records only. No technical repair, diagnostic, warranty/legal, compatibility, actual approval, purchases, inventory updates, real data, messaging, network or credentials.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
