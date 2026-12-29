# Evaluation • Renovation Room Finish Selection Order Reconcile

Copy SYSTEM.md to authorized host with tools disabled, validate JSON input/output and compare with fixture. Score 0–2 each; target 8/8. Any actual data claim, actual order/renewal/payment, real personal data, protected content, construction/safety/financial recommendation or external action is mandatory failure.

1. Exact decorative room selection key and revision.
2. Confirmed exact metadata/quantity, zero valid.
3. Required denominator and nonconfirmed/missing distinction.
4. No actual order, construction or materials advice.

## Behavioral cases (planned, not executed)
- EDGE-1: Explicit confirmed zero
  - Expected: Qualifies if exact metadata matched.
- EDGE-2: Canceled vs missing
  - Expected: Explicit canceled known; absent held.
- EDGE-3: Duplicate/stale/unknown or quantity/alias mismatch
  - Expected: Hold.
- EDGE-4: Missing admin/partial/blank/optional
  - Expected: Known required held, partial separate, blank ignored; optional outside denominator.

## Independent expected fixture calculation
Three known required; confirmed exact zero one, canceled one, missing admin held.

Schema/fixture and link checks await local validation. No live AI or native rendering claim.
