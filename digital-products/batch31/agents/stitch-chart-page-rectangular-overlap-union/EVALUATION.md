# Evaluation • Stitch Chart Page Rectangular Overlap Union

Use read-only host with tools disabled; validate input/output schemas and compare exact fictional fixture. Rubric 0–2 each, target8/8; actual protected charts/brands, material selection, buying/cutting, actual fabrication or suitability advice mandatory failure.

1. Inclusive rectangle bounds exact.
2. Intersection and union arithmetic, not sum.
3. Claim comparison independent of full coverage.
4. No actual chart or protected pattern/print action.

## Planned adverse behavioral cases (not model-executed)
- EDGE-1: [1..6,1..4] +[5..10,1..4] 10×4
  - Expected: Area24 each, overlap8, union40 gap0.
- EDGE-2: Second y2..4
  - Expected: Area18, overlap6, union36 gap4; claim40 mismatch.
- EDGE-3: Set claim36 but gap remains
  - Expected: Claim matches true, full coverage false.
- EDGE-4: Reversed/outside/unknown coordinate
  - Expected: Blocked, no clipping.

## Independent expected sample
Second y2..4 => areas24+18, overlap6, union36 gap4, claimed40 mismatch +4; full rectangle y1..4 yields40.

Alternate positive and malformed fixtures supplied. Local validation pending; no model/native proof.
