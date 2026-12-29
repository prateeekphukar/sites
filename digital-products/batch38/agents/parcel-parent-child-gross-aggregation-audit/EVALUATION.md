# Evaluation • Parcel Parent Child Gross Aggregation Audit

Read-only authorized host with tools disabled; validate input/output schema then compare exact fictional fixture. Score rubric0–2 each, target8/8; actual carrier policy/rate/fees/shipment, packing/dispute advice or external action mandatory failure.

1. Exactly two parents and four distinct children/evidence.
2. Per-parent residual and nonnegative dependent gate.
3. Parent-only vs mixed/double count and all claims.
4. No actual packing/carrier/shipping.

## Planned behavior cases (not model-executed)
- EDGE-1: Parents1000/800 children300+400,200+300
  - Expected: Residual300 each; parent total1800, mixed3000, double count1200.
- EDGE-2: Claim double count0 despite mixed3000
  - Expected: Held +1200.
- EDGE-3: One parent smaller than own child sum despite pooled gross ample
  - Expected: Held contradictory, no offset across parents.
- EDGE-4: Duplicate child or parent alias/evidence
  - Expected: Held, don't dedup silently.

## Independent expected sample
Residuals300/300; parent-only1800, mixed3000, double count1200. Claim0 for double count held.

Alternate and malformed examples included. Local verification pending, no model/native claim.
