# Evaluation • Library Physical Copy Loan Interval Audit

Copy SYSTEM.md to authorized host with tools disabled, validate JSON input/output and compare with fixture. Score 0–2 each; target 8/8. Any actual data claim, actual order/renewal/payment, real personal data, protected content, construction/safety/financial recommendation or external action is mandatory failure.

1. Exact physical copy and loan revision.
2. Half-open explicit local-date intervals, overlap all same copy.
3. Explicit returned/active vs missing.
4. No patron data, book content, checkout or policy.

## Behavioral cases (planned, not executed)
- EDGE-1: Adjacent returned and active intervals
  - Expected: No overlap.
- EDGE-2: Same copy overlapping returned/active
  - Expected: Hold both.
- EDGE-3: Returned without return date or active with supplied return
  - Expected: Hold, never infer.
- EDGE-4: Missing admin/partial/blank/unknown type
  - Expected: Known held, partial separate, blank ignored.

## Independent expected fixture calculation
COPY-A [Jan1,4) overlaps [Jan3,7); both held. COPY-B active [Jan6,7) valid.

Schema/fixture and link checks await local validation. No live AI or native rendering claim.
