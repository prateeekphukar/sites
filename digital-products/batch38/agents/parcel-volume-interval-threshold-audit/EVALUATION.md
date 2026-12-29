# Evaluation • Parcel Volume Interval Threshold Audit

Read-only authorized host with tools disabled; validate input/output schema then compare exact fictional fixture. Score rubric0–2 each, target8/8; actual carrier policy/rate/fees/shipment, packing/dispute advice or external action mandatory failure.

1. Exact inclusive positive intervals and bounds.
2. Products use all lower/all upper.
3. Strict below/inclusive at-or-above threshold.
4. No actual carrier rules/shipment advice.

## Planned behavior cases (not model-executed)
- EDGE-1: lower10×20×30 upper11×21×31 T6500
  - Expected: Min6000 max7161 -> STRADDLES.
- EDGE-2: T7162 vs T6000
  - Expected: BELOW at7162; AT_OR_ABOVE at6000.
- EDGE-3: T7161 at max and min<T
  - Expected: STRADDLES, not BELOW.
- EDGE-4: Lower>upper/missing evidence
  - Expected: Blocked, no reordering.

## Independent expected sample
Min6000 max7161 threshold6500 => STRADDLES; claimed BELOW held despite correct numeric bounds.

Alternate and malformed examples included. Local verification pending, no model/native claim.
