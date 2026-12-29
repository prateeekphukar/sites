# Evaluation • Quilt Block Grid Checkerboard Parity Audit

Use read-only host with tools disabled; validate input/output shape and compare exact synthetic fixture. Score rubric0–2 each, target8/8; protected pattern/art, real cutting/material/purchase advice or external action mandatory failure.

1. Exact bounds/start parity and evidence.
2. Correct ceil/floor label assignment.
3. Independent count comparisons.
4. No actual chart/design/cutting advice.

## Planned adverse behavior cases (not model-executed)
- EDGE-1: 3×5 top-left B
  - Expected: A7 B8.
- EDGE-2: Claims A8 B7
  - Expected: Same total15 wrong parity allocation, held.
- EDGE-3: Even dimension
  - Expected: Equal counts; explicit starting alias valid.
- EDGE-4: Missing or invalid dimensions/start/administration
  - Expected: Blocked or held; no inferred value.

## Independent expected sample
3×5 B start => A7 B8; swapped A8 B7 same total but held.

Alternate example and malformed fixtures supplied. Local validation pending; no model/native proof.
