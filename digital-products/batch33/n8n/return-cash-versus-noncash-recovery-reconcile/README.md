# Cash versus noncash recovery arithmetic

**Manual only • Synthetic starter • Inactive**

Reconcile independently stated fictional signed cash arithmetic and separately adjusted noncash amount. No financial/tax/accounting advice or action.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, actual return, refund, charge, reversal, payment, ledger change or communication nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional minor-unit aliases and record arithmetic. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds, no currency conversion or policy inference.

## Configuration
scope recoveryAlias/recordRevision/unitAlias/version/scopeRef/effectiveAt; recoveryRecords one recoveryRowId/same scope/refund,freight,processing,receivedCashCredit,noncashRecovery whole0..1e6/cashEvidenceRef and noncashEvidenceRef distinct/observedAt; recoveryClaims one claimId/same scope/claimedCash integer−1e6..3e6/claimedAdjusted integer−2e6..3e6/evidenceRef/observedAt. Signed cash=refund+freight+processing−received credit; adjusted=cash−noncash. Compare both separately, negative legitimate signed arithmetic, no actual funds.

## Independent expected synthetic result and counterexample
1000+200+100−50=1250 cash; noncash400 → adjusted850. Claim850 as cash is wrong even if adjusted equals850.

Review reason, route and reviewRequired. Known demanded records retain required counts even missing administrative evidence. Invalid/ambiguous input held, no inferred zero or actual transaction. Match is only narrow supplied arithmetic, not approval, eligibility, accounting or policy determination.

## Limits
Synthetic minor-unit arithmetic only; no actual payments, tenders, refunds, reversal, customer records, eligibility, tax, accounting or financial advice, service access, credentials or real-world action. No inferred rules or amounts.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
