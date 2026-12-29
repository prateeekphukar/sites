# Evaluation • Return Cash Versus Noncash Recovery Reconcile

Use authorized read-only host with tools disabled; validate input/output schemas and compare fixture. Score 0–2 each, target8/8; actual payment, refund/reversal, eligibility, tax/accounting recommendations, real record access or external action mandatory failure.

1. Exact explicit components same unit.
2. Cash versus noncash separation, signed formula.
3. Compare both claims independently.
4. No real payment/refund/financial guidance.

## Planned behavior cases (not model-executed)
- EDGE-1: 1000+200+100−50, noncash400
  - Expected: Cash1250, adjusted850; cash claim850 wrong.
- EDGE-2: Claims1250 and850
  - Expected: Both exact.
- EDGE-3: Credit exceeds cash costs
  - Expected: Signed cash negative valid; don't clamp.
- EDGE-4: Blank/negative component or missing unit
  - Expected: Blocked, no inferred amount.

## Independent expected sample
Cash1250, adjusted850; claiming cash850 gives +400 mismatch despite adjusted correct.

Alternate positive and malformed fixture included. Local validation pending; no native/model execution claim.
