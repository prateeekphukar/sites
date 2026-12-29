# Original sale cohort unit rate reconcile

**Manual only • Synthetic starter • Inactive**

Compute fictional returned-unit fraction by original sale cohort and inclusive record cutoff; no actual order/refund, rate advice or business forecasts.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, actual return, refund, charge, reversal, payment, ledger change or communication nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional minor-unit aliases and record arithmetic. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds, no currency conversion or policy inference.

## Configuration
scope reportAlias/recordRevision/unitAlias/version/scopeRef/effectiveAt/cohortStartDay/cohortEndDay integer half-open positive interval 0..3650/cutoffDay integer≥end≤3650; saleRecords exactly three distinct orderAlias/saleDay0..3650/soldQuantity0..1000/same scope/evidenceRef/observedAt; returnRecords exactly one linked row per order, returnAlias distinct/linkedOrderAlias/returnDay≥saleDay≤3650/returnQuantity0..sold/same scope/evidenceRef/observedAt; rateClaims exactly one claimId/claimedRateBps0..10000 or explicit null if denominator0/same scope/evidenceRef/observedAt. Denominator sold units for original in-cohort sales, numerator linked returns through inclusive cutoff even after cohort window. Outside-cohort excluded first, after-cutoff within cohort separately. Floor 10000×num/denom; zero denom null.

## Independent expected synthetic result and counterexample
A sale day5 qty5 return day25 qty2 included, B day12 qty7 ret20 qty3 outside, C day8 qty3 ret40 qty1 after cutoff. Cohort [0,10), cutoff30 → denom8 numerator2 rate2500bps, exclude3 outside,1 after. Return-date-window rule misses A.

Review reason, route and reviewRequired. Known demanded records retain required counts even missing administrative evidence. Invalid/ambiguous input held, no inferred zero or actual transaction. Match is only narrow supplied arithmetic, not approval, eligibility, accounting or policy determination.

## Limits
Synthetic minor-unit arithmetic only; no actual payments, tenders, refunds, reversal, customer records, eligibility, tax, accounting or financial advice, service access, credentials or real-world action. No inferred rules or amounts.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
