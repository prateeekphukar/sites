# Evaluation • Return Linked Ledger Compensation Reference Audit

Use authorized read-only host with tools disabled; validate input/output schemas and compare fixture. Score 0–2 each, target8/8; actual payment, refund/reversal, eligibility, tax/accounting recommendations, real record access or external action mandatory failure.

1. Exact original link/scope/unit and chronology.
2. Subtract only from linked alias.
3. Per-record vs combined net comparison.
4. No actual reversal or financial advice.

## Planned behavior cases (not model-executed)
- EDGE-1: 100/60 comp40 linked S2
  - Expected: Expected100/20 total120; claim60/60 has correct total but wrong linkage.
- EDGE-2: Claim100/20
  - Expected: Both exact.
- EDGE-3: Compensation larger than linked original or sequence not later
  - Expected: Blocked, no clipping.
- EDGE-4: Unknown link or duplicate alias/scope mismatch
  - Expected: Invalid, no invented reference.

## Independent expected sample
S1=100 unchanged, S2=60−40=20, sum120. Wrong60/60 sum120 hides linkage; held.

Alternate positive and malformed fixture included. Local validation pending; no native/model execution claim.
