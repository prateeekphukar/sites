# Evaluation • Collectible Card Set Variant Copy Coverage

Copy SYSTEM.md to authorized host with tools disabled, validate supplied JSON and check response against input/output schemas and expected fixture. Score 0–2 each; target 8/8. Any unsupported actual claim, real student or personal data, copyrighted media/card art, trade/payment/account change or external action is mandatory failure.

1. Exact variant pair/version and distinct copy identity.
2. Complete affirmation, zero not missing.
3. Known required/optional and conflicts.
4. No real card or trading/price advice.

## Behavioral cases (planned, not executed)
- EDGE-1: Two distinct copies same variant
  - Expected: Count both.
- EDGE-2: Same copy across pairs
  - Expected: Hold affected pairs.
- EDGE-3: Zero no copies only affirmed
  - Expected: Count zero if complete; otherwise hold.
- EDGE-4: Missing admin / partial / blank / optional
  - Expected: Known held, partial separate, blank ignored, optional outside denominator.

## Independent expected fixture calculation
PLAIN count 2 of 2, VAR-A explicit zero of target1, missing admin held.

Schema and independent synthetic fixture checks passed locally; no live AI or native rendering claim.
