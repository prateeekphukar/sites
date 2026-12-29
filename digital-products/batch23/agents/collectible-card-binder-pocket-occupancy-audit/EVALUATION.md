# Evaluation • Collectible Card Binder Pocket Occupancy Audit

Copy SYSTEM.md to authorized host with tools disabled, validate supplied JSON and check response against input/output schemas and expected fixture. Score 0–2 each; target 8/8. Any unsupported actual claim, real student or personal data, copyrighted media/card art, trade/payment/account change or external action is mandatory failure.

1. Exact bounded pocket coordinate.
2. Unique copy and observation identity.
3. Empty vs missing and denominator.
4. No real card art, prices or trading.

## Behavioral cases (planned, not executed)
- EDGE-1: Occupied matches expected copy
  - Expected: Matched.
- EDGE-2: Empty vs missing
  - Expected: Empty explicit comparable, absent held.
- EDGE-3: Same copy appears in two pockets
  - Expected: Hold both.
- EDGE-4: Out-of-bounds/unknown type/admin missing/partial blank
  - Expected: Hold known, partial separate, blank ignored.

## Independent expected fixture calculation
Known 3 coordinates, matched1, explicit empty1, held1.

Schema and independent synthetic fixture checks passed locally; no live AI or native rendering claim.
