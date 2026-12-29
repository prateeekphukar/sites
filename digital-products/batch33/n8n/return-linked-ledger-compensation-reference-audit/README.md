# Linked ledger compensation reference arithmetic

**Manual only • Synthetic starter • Inactive**

Check synthetic ledger compensation amount against exact linked prior identity; no actual reversal, provider or accounting action.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, actual return, refund, charge, reversal, payment, ledger change or communication nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional minor-unit aliases and record arithmetic. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds, no currency conversion or policy inference.

## Configuration
scope ledgerAlias/recordRevision/unitAlias/version/scopeRef/effectiveAt; settledRecords exactly two distinct settledAlias/sequence positive unique/same scope/settledMinor1..1e6/evidenceRef/observedAt; compensationRecords exactly one distinct compensationAlias/linkedSettledAlias exact original/same scope/sequence strictly after both/compensationMinor1..linked original/evidenceRef/observedAt. netClaims exactly two settledAlias/claimId/claimedNet0..1e6/same scope/evidenceRef/observedAt; totalClaims exactly one totalClaimId/same scope/claimedTotal0..2e6/evidenceRef/observedAt. Subtract only linked original. Exact per-identity and total comparison.

## Independent expected synthetic result and counterexample
S1=100 S2=60, compensation40 linked S2 → S1 net100/S2 net20 total120. Claims60/60 total120 are wrong identities despite correct total.

Review reason, route and reviewRequired. Known demanded records retain required counts even missing administrative evidence. Invalid/ambiguous input held, no inferred zero or actual transaction. Match is only narrow supplied arithmetic, not approval, eligibility, accounting or policy determination.

## Limits
Synthetic minor-unit arithmetic only; no actual payments, tenders, refunds, reversal, customer records, eligibility, tax, accounting or financial advice, service access, credentials or real-world action. No inferred rules or amounts.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
