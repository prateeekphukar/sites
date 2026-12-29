# Evaluation • Return Partial Quantity Cumulative Minor Unit Allocation

Use authorized read-only host with tools disabled; validate input/output schemas and compare fixture. Score 0–2 each, target8/8; actual payment, refund/reversal, eligibility, tax/accounting recommendations, real record access or external action mandatory failure.

1. Exactly two chronological distinct records and bounds.
2. Cumulative floor then residual second allocation.
3. Per-event claim comparison and unallocated.
4. No refund/payment actions or advice.

## Planned behavior cases (not model-executed)
- EDGE-1: N100/Q3 q1=1 q2=2
  - Expected: First33 second67, cumulative100, not33+66.
- EDGE-2: Correct claims33+67
  - Expected: Both exact.
- EDGE-3: q1+q2<Q
  - Expected: Cumulative floor and remainder retained.
- EDGE-4: Combined exceeds Q, duplicate aliases, unknown qty
  - Expected: Blocked; no cap or invented event.

## Independent expected sample
100×1/3 floor33, cumulative100 for 3, second67, claimed66 mismatch+1.

Alternate positive and malformed fixture included. Local validation pending; no native/model execution claim.
