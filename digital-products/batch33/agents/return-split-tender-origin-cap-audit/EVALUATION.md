# Evaluation • Return Split Tender Origin Cap Audit

Use authorized read-only host with tools disabled; validate input/output schemas and compare fixture. Score 0–2 each, target8/8; actual payment, refund/reversal, eligibility, tax/accounting recommendations, real record access or external action mandatory failure.

1. Exact two distinct tender origin records.
2. Prior remaining and excess per origin.
3. Pooled diagnostic not eligible gate.
4. No payment/refund actions or eligibility advice.

## Planned behavior cases (not model-executed)
- EDGE-1: Capture60/40, prior50/0, later20/10
  - Expected: Remaining10/40, excess10/0, pooled later30≤50 but per tender holds.
- EDGE-2: Later10/20
  - Expected: Both exact within per-origin caps.
- EDGE-3: Prior>capture or negative
  - Expected: Blocked, no clipping.
- EDGE-4: Duplicate or missing tender alias/amount
  - Expected: Invalid, no inferred credit.

## Independent expected sample
Origins remaining10/40; later20/10 excess10 on first; pooled remaining50 vs30 passes diagnostic only. Later10/20 per-origin pass.

Alternate positive and malformed fixture included. Local validation pending; no native/model execution claim.
