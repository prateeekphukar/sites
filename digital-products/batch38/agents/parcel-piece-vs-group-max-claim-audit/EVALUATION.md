# Evaluation • Parcel Piece Versus Group Max Claim Audit

Read-only authorized host with tools disabled; validate input/output schema then compare exact fictional fixture. Score rubric0–2 each, target8/8; actual carrier policy/rate/fees/shipment, packing/dispute advice or external action mandatory failure.

1. Exact two independent evidenced records/unit/scope.
2. Max per-piece vs max pooled explicit.
3. Compute signed deltas for all three claims.
4. No real carrier, fee, shipment or advice.

## Planned behavior cases (not model-executed)
- EDGE-1: (8,3),(2,9)
  - Expected: Piece17, group12, gap5.
- EDGE-2: Claim P12, G12 gap0
  - Expected: Held despite valid group number.
- EDGE-3: Correct17,12,5
  - Expected: Matches.
- EDGE-4: Duplicate alias/evidence or missing value
  - Expected: Held; no assumed zero.

## Independent expected sample
P=max(8,3)+max(2,9)=17, G=max(10,12)=12, gap5; pooled12 cannot substitute.

Alternate and malformed examples included. Local verification pending, no model/native claim.
