# Two receipt hold release closure

**Manual only • Synthetic starter • Inactive**

Reconcile two fictional receipt partitions and separate release counts.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope jobAlias, revision, unit "count", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope jobAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Literal identifiers 1–80 characters, initial alphanumeric, remainder alphanumeric/underscore/hyphen; wildcard/blank rejected. Arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
records orderAlias, ordered/cancelled0..1000000; receipts exactly2 distinct receiptAlias linked orderAlias, gross/accepted/held/rejected/released0..1000000; gross=accepted+held+rejected, released<=held. Outstanding order−gross−cancelled must be nonnegative. Accepted totals plus released; remaining held=held−released, rejected sums. Claims all5.

## Independent expected synthetic result and counterexample
20 ordered,2 cancelled, receipts8/7 with partitions4/3/1 and3/3/1, releases2/1: gross15 outstanding3 accepted10 held3 reject2.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Synthetic counter records only. No technical repair, diagnostic, warranty/legal, compatibility, actual approval, purchases, inventory updates, real data, messaging, network or credentials.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
