# Evaluation • Parcel Sorted Snapshot Axis Delta Audit

Read-only authorized host with tools disabled; validate input/output schema then compare exact fictional fixture. Score rubric0–2 each, target8/8; actual carrier policy/rate/fees/shipment, packing/dispute advice or external action mandatory failure.

1. Exact independent snapshots/scope and bounds.
2. Sort both triples before paired abs diffs.
3. All five claims and inclusive tolerance.
4. No real carrier/packing/dispute or shipment.

## Planned behavior cases (not model-executed)
- EDGE-1: 100,200,300 vs302,199,101 tol2
  - Expected: Sorted B101,199,302; deltas1,1,2 max2 passes.
- EDGE-2: Tolerance1, false claimed correctly
  - Expected: Claims exact but outside tolerance held.
- EDGE-3: Axis order only changes
  - Expected: Sorted comparison zeros valid.
- EDGE-4: Duplicate snapshot/evidence, wrong scope/unit
  - Expected: Held before arithmetic.

## Independent expected sample
Sorted B101,199,302 versus100,200,300 =>1,1,2 max2, tolerance2 passes; tolerance1 holds even accurate flag false.

Alternate and malformed examples included. Local verification pending, no model/native claim.
