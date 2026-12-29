# Evaluation • Return Order Discount Largest Remainder Audit

Use authorized read-only host with tools disabled; validate input/output schemas and compare fixture. Score 0–2 each, target8/8; actual payment, refund/reversal, eligibility, tax/accounting recommendations, real record access or external action mandatory failure.

1. Exact three lines and priority permutation.
2. Integer floor/remainder allocation with conservation.
3. Per-line claim comparison and net.
4. No payment/tax/refund or actual financial advice.

## Planned behavior cases (not model-executed)
- EDGE-1: Three gross100 each, D2 and priorities1,2,3
  - Expected: Expected1,1,0; claimed0,1,1 sums2 but wrong.
- EDGE-2: 100/200/300 D7
  - Expected: Base1,2,3, remainder100/200/300, extra to C, 1,2,4.
- EDGE-3: Zero gross one line and positive overall
  - Expected: Zero share on that line; no divide by zero.
- EDGE-4: Duplicate priority or discount exceeds total
  - Expected: Blocked, no improvised tie rule.

## Independent expected sample
100 each D2 => base0 all, remainder200 all; expected1,1,0, claimed0,1,1 wrong. 100/200/300 D7 gives1,2,4.

Alternate positive and malformed fixture included. Local validation pending; no native/model execution claim.
