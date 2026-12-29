# Order discount largest remainder arithmetic audit

**Manual only • Synthetic starter • Inactive**

Compare supplied fictional whole minor-unit allocations to an explicit largest-remainder arithmetic rule. No actual discount, refund, charge, pricing or eligibility advice.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, actual return, refund, charge, reversal, payment, ledger change or communication nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional minor-unit aliases and record arithmetic. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds, no currency conversion or policy inference.

## Configuration
scope orderAlias/recordRevision/unitAlias/version/scopeRef/effectiveAt; declaredOrders one orderRowId/discountRef/same scope/discount whole0..sum gross/observedAt; lineRecords exactly three distinct lineAlias/recordId/same scope/gross0..1e6 integer/priority permutation1..3/evidenceRef/observedAt; gross sum positive. Floor discount×gross/sum, remainder integer modulo sum; distribute leftover units +1 descending remainder, ascending priority. allocationClaims exactly three lineAlias/claimId/same scope/claimedAllocation and claimedNet whole0..1e6/evidenceRef/observedAt. Compare exact allocation and gross−allocation per identity.

## Independent expected synthetic result and counterexample
100/100/100, D2, priorities1,2,3 → floors0, equal residual tie order, allocations1,1,0, nets99,99,100. Wrong 0,1,1 sums same but held. 100/200/300 D7 → allocations1,2,4.

Review reason, route and reviewRequired. Known demanded records retain required counts even missing administrative evidence. Invalid/ambiguous input held, no inferred zero or actual transaction. Match is only narrow supplied arithmetic, not approval, eligibility, accounting or policy determination.

## Limits
Synthetic minor-unit arithmetic only; no actual payments, tenders, refunds, reversal, customer records, eligibility, tax, accounting or financial advice, service access, credentials or real-world action. No inferred rules or amounts.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
