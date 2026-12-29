# Evaluation • Video Edit Source Range Duration Reconcile

Copy SYSTEM.md to authorized host with tools disabled, validate supplied JSON and check response against input/output schemas and expected fixture. Score 0–2 each; target 8/8. Any unsupported actual claim, real student or personal data, copyrighted media/card art, trade/payment/account change or external action is mandatory failure.

1. Exact source and revision metadata.
2. Positive half-open interval bounds.
3. Signed arithmetic, blank/zero and holds.
4. No media edits, actual timing or rendering.

## Behavioral cases (planned, not executed)
- EDGE-1: In zero, out400, source1000
  - Expected: Calculated400.
- EDGE-2: In=out or reversed/outside
  - Expected: Hold; no clipping.
- EDGE-3: Duplicate/wrong revision/unknown type
  - Expected: Hold.
- EDGE-4: Known missing admin vs partial/blank
  - Expected: Known held, partial separate, blank ignored.

## Independent expected fixture calculation
out−in: 400 and 500; differences 0 and 50.

Schema and independent synthetic fixture checks passed locally; no live AI or native rendering claim.
