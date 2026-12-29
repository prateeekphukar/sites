# Evaluation • Renovation Room Finish Allowance Reconcile

Copy SYSTEM.md to authorized host with tools disabled, validate JSON input/output and compare with fixture. Score 0–2 each; target 8/8. Any actual data claim, actual order/renewal/payment, real personal data, protected content, construction/safety/financial recommendation or external action is mandatory failure.

1. Exact line/revision/currency amounts.
2. Signed cents and explicit zero.
3. Complete-only totals; holds and partial.
4. No real financial/order/construction advice.

## Behavioral cases (planned, not executed)
- EDGE-1: Explicit zero vs blank
  - Expected: Zero comparable, blank held.
- EDGE-2: Mixed currency/version or duplicate
  - Expected: Hold.
- EDGE-3: Incomplete affirmation or extra line
  - Expected: Suppress totals.
- EDGE-4: Known admin missing vs partial/blank
  - Expected: Known denom held, partial separate, blank ignored.

## Independent expected fixture calculation
Line A +200, line B zero, line C held; all complete totals null.

Schema/fixture and link checks await local validation. No live AI or native rendering claim.
