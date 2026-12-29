# Evaluation • Freelance Rate Version Window Minute Split

Copy SYSTEM.md to authorized read-only host with tools disabled; validate input/output schemas and compare fixture. Score 0–2 each, target 8/8; actual personal records, time capture, payroll/financial policy recommendations, billing, contract actions or external action mandatory failure.

1. Exact two rate version windows and scope.
2. Coverage union/gap/overlap before weighting.
3. Independent per-version and total evidence compare.
4. No actual rates/payment/finance.

## Planned behavioral cases (not model-executed)
- EDGE-1: Session[0,60), V1[0,30)×2 V2[30,60)×3
  - Expected: 30×2+30×3=150, not latest180.
- EDGE-2: V1[0,40), V2[30,60)
  - Expected: 10 overlap, union60; point totals null.
- EDGE-3: V1[0,25), V2[35,60)
  - Expected: 10 gap; points null.
- EDGE-4: Explicit point rate zero, wrong recorded breakdown or duplicate evidence
  - Expected: Zero valid; compare records exact; held mismatch/invalid.

## Independent expected sample
30+30 covered, gap/overlap0; contributions60+90=150 points. Recorded latest180 mismatch −30, wrong version breakdown.

Local validation pending; no live model or native visual claim.
