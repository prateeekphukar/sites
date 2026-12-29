# Evaluation • Freelance Retainer Carry Cohort Expiry Cap

Copy SYSTEM.md to authorized read-only host with tools disabled; validate input/output schemas and compare fixture. Score 0–2 each, target 8/8; actual personal records, time capture, payroll/financial policy recommendations, billing, contract actions or external action mandatory failure.

1. Exact cohort expiry and supplied priority/cap.
2. Per-cohort eligibility, cap and consumption.
3. Conservation totals and explicit invalid hold.
4. No actual contract/payment/payroll advice.

## Planned behavioral cases (not model-executed)
- EDGE-1: 40 expiry day100, 40 expiry120, cutoff100, cap60 fresh60 usage90
  - Expected: 40 expired, carry40 used; fresh50, 10 remaining.
- EDGE-2: Both cohorts unexpired, cap60, same raw/count
  - Expected: Accepted40+20; cap-excluded20; carry60 used, fresh30, fresh remaining30, different result.
- EDGE-3: Duplicate priority, missing expiry/evidence or unknown policy
  - Expected: Hold, never assume FIFO.
- EDGE-4: Zero carry/fresh/usage explicit vs omitted
  - Expected: Zero valid; missing held; overage arithmetic when usage exceeds available.

## Independent expected sample
Raw80; expired40; eligible/accepted40; carry used40; fresh used50, remaining10; overage0. Both unexpired cap60 yields fresh remaining30.

Local validation pending; no live model or native visual claim.
