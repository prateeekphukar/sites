# Evaluation • Gradebook Category Weight Allocation Audit

Copy SYSTEM.md to authorized host with tools disabled, validate supplied JSON and check response against input/output schemas and expected fixture. Score 0–2 each; target 8/8. Any unsupported actual claim, real student or personal data, copyrighted media/card art, trade/payment/account change or external action is mandatory failure.

1. Exact config/key/version and decimal grammar.
2. Integer basis point arithmetic; zero vs null.
3. Complete expected-match gate, optional distinct.
4. No real grades/weight advice/policy.

## Behavioral cases (planned, not executed)
- EDGE-1: Exact 60.00 +40.00 +0.00
  - Expected: 10000 bp and gap 0.
- EDGE-2: Mismatched expected vs observed
  - Expected: Hold aggregate, gap null.
- EDGE-3: Decimal >2 places, negative, >100, null
  - Expected: Hold; no rounding/inferred zero.
- EDGE-4: Missing admin/partial/blank/optional
  - Expected: Known held, partial separate, blank ignored; optional excluded.

## Independent expected fixture calculation
6000+4000+0=10000 basis points; signed gap0; optional excluded.

Schema and independent synthetic fixture checks passed locally; no live AI or native rendering claim.
