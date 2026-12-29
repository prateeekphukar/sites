# Evaluation • Quilt Sashing Segment Cornerstone Count Audit

Use read-only host with tools disabled; validate input/output shape and compare exact synthetic fixture. Score rubric0–2 each, target8/8; protected pattern/art, real cutting/material/purchase advice or external action mandatory failure.

1. Exact positive grid dimensions and scope/admin.
2. Interior-only horizontal/vertical/corners formulas.
3. Singleton zeros and independent comparisons.
4. No real pattern/material/cutting action.

## Planned adverse behavior cases (not model-executed)
- EDGE-1: 3×4
  - Expected: H8 V9 corners6.
- EDGE-2: 1×1
  - Expected: All interior quantities zero explicit, valid.
- EDGE-3: 1×4
  - Expected: H0 V3 corners0; outer edge not included.
- EDGE-4: Swap horizontal/vertical claims
  - Expected: Held despite same total segments.

## Independent expected sample
3×4 H8 V9 corners6; 1×1 all zero. Swapped claims same segment total fails individual fields.

Alternate example and malformed fixtures supplied. Local validation pending; no model/native proof.
