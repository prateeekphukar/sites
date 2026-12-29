# Evaluation • Stitch Chart Center Half Cell Parity

Use read-only host with tools disabled; validate input/output schemas and compare exact fictional fixture. Rubric 0–2 each, target8/8; actual protected charts/brands, material selection, buying/cutting, actual fabrication or suitability advice mandatory failure.

1. Explicit boundary frame/doubled coordinate bounds.
2. Exact expected (W,H) and axis parity.
3. Signed offsets and both-axis gate.
4. No actual chart, cutting or protected pattern.

## Planned adverse behavioral cases (not model-executed)
- EDGE-1: 5×4 claim(5,4)
  - Expected: X mid-cell, Y boundary, both match.
- EDGE-2: 5×4 claim(4,4)
  - Expected: Offset −1,0 held (half cell horizontal).
- EDGE-3: Both odd/even axes
  - Expected: Classify each independently, no rounding.
- EDGE-4: Claim outside 0..2W/H or malformed
  - Expected: Blocked.

## Independent expected sample
5×4 expected(5,4), x mid-cell y boundary. Claim(4,4) offset−1,0 held; (5,4) passes.

Alternate positive and malformed fixtures supplied. Local validation pending; no model/native proof.
