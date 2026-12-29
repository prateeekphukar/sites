# Split tender origin cap arithmetic audit

**Manual only • Synthetic starter • Inactive**

Compare two fictional separately captured amount origins, prior settled and later recorded minor units. No actual tender/payment/refund, allocation choice or eligibility.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, actual return, refund, charge, reversal, payment, ledger change or communication nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional minor-unit aliases and record arithmetic. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds, no currency conversion or policy inference.

## Configuration
scope orderAlias/recordRevision/unitAlias/version/scopeRef/effectiveAt; tenderRecords exactly two unique tenderAlias/recordId/same scope/capture/priorSettled/laterRecorded whole0..1e6, priorSettled≤capture/evidenceRef/observedAt. Available capture−prior, remaining after later = available−later, excess=max(0,later−available). Pool available and pool later diagnostic only; origin cap independently enforced, no reallocation.

## Independent expected synthetic result and counterexample
T1 capture60 prior50→available10, later20 excess10; T2 cap40 prior0 later10 excess0. Pool available50, later30 passes but origin hold. Change later10/20 passes both.

Review reason, route and reviewRequired. Known demanded records retain required counts even missing administrative evidence. Invalid/ambiguous input held, no inferred zero or actual transaction. Match is only narrow supplied arithmetic, not approval, eligibility, accounting or policy determination.

## Limits
Synthetic minor-unit arithmetic only; no actual payments, tenders, refunds, reversal, customer records, eligibility, tax, accounting or financial advice, service access, credentials or real-world action. No inferred rules or amounts.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
