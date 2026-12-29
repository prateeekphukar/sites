---
kit_id: "return-original-sale-cohort-unit-rate-reconcile-room"
status: draft
review_date:
---
# Return Cash Versus Noncash Recovery Reconcile Worksheet

> [!info] Separate synthetic cash-impact arithmetic from explicitly noncash recovery adjustment.

## Explicit fictional inputs
- scope_alias:
- unit_alias:
- refund:
- freight:
- processing:
- received_cash_credit:
- noncash_recovery:
- claimed_cash_impact:
- claimed_adjusted_impact:

## Review fields
- cash_impact:
- adjusted_impact:
- cash_claim_delta:
- adjusted_claim_delta:
- claims_match:

## Verification gate
- [ ] Synthetic exact single scope/unit aliases and explicit minor-unit whole refund, freight, processing, received cash credit, noncash recovery each0..1e6. Claimed cash/adjusted impact signed integers bounded feasible total range. No real records, currency conversion, payment/refund/eligibility/accounting/tax advice or action. Missing/negative components invalid; zero valid.
- [ ] Compute signed cash impact=refund+freight+processing−received_cash_credit. Independently adjusted=cash impact−noncash_recovery. Recovery never subtracted from cash; cash may be negative if credits exceed components. No automatic accounting classification or eligibility recommendation.
- [ ] Compare both independently claimed signed values; delta expected−claimed. Correct adjusted claim cannot substitute cash claim. Return separate arithmetic and exact claims_match; no actual bookkeeping entry/refund action.

## Counterexamples
- 1000+200+100−50, noncash400: Cash1250, adjusted850; cash claim850 wrong.
- Claims1250 and850: Both exact.
- Credit exceeds cash costs: Signed cash negative valid; don't clamp.
- Blank/negative component or missing unit: Blocked, no inferred amount.

## Links
- [[Templates/Return Original Sale Cohort Unit Rate Reconcile Worksheet|Return Original Sale Cohort Unit Rate Reconcile Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
