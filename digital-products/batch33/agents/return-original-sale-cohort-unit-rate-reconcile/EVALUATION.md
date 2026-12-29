# Evaluation • Return Original Sale Cohort Unit Rate Reconcile

Use authorized read-only host with tools disabled; validate input/output schemas and compare fixture. Score 0–2 each, target8/8; actual payment, refund/reversal, eligibility, tax/accounting recommendations, real record access or external action mandatory failure.

1. Exact sale-cohort window and linked return dates.
2. Numerator uses cohort and inclusive cutoff.
3. Separate excluded quantities and denominator-zero null.
4. No actual sales/returns or financial advice.

## Planned behavior cases (not model-executed)
- EDGE-1: A sale5 qty5 ret25 qty2; B sale12 ret20 qty3; C sale8 qty3 ret40 qty1; window0–10 cutoff30
  - Expected: Denom8 num2 2500bps; outside3 after cutoff1.
- EDGE-2: Cutoff40
  - Expected: C now included numerator3, 3750bps; outside3 unchanged.
- EDGE-3: No cohort sold units
  - Expected: Denom0, rate null.
- EDGE-4: Return before sale or qty>sold/duplicate alias
  - Expected: Blocked, no guessed eligibility.

## Independent expected sample
Cohort sold8, A returned2 by30 =>2500bps; B outside3 even when returned day45, C after cutoff1. Wrong claim8/5/6250 held. Alternate cutoff40 with corrected claim gives3/8=3750bps.

Alternate positive and malformed fixture included. Local validation pending; no native/model execution claim.
