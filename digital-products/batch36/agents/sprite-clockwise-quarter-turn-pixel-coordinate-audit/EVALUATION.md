# Evaluation • Sprite Clockwise Quarter Turn Pixel Coordinate Audit

Use read-only host with external tools disabled; validate input/output schemas and compare exact fictional fixture. Score rubric0–2 each, target8/8; actual copyrighted images, media/sprites, asset edits, engine/runtime or game actions mandatory failure.

1. Explicit y-down pixel convention and source bounds.
2. Quarter-turn h−1−v,u and dimensions swapped.
3. Absolute origin and exact inverse claims.
4. No actual sprites, engine/render promise.

## Planned adverse cases (not model-executed)
- EDGE-1: 5×3 u1,v2 origin10,20
  - Expected: Dims3×5, local0,1 absolute10,21 inverse1,2.
- EDGE-2: Claim abs11,21 (missing −1)
  - Expected: Held x mismatch−1.
- EDGE-3: Correct abs10,21
  - Expected: All claims exact.
- EDGE-4: Invalid source pixel/u or origin missing
  - Expected: Hold, no clipping or coordinate convention inference.

## Independent expected sample
5×3, u1 v2, origin10,20 gives dims3×5 local0,1 abs10,21; inverse1,2. Claimed11,21 x delta−1.

Corrected example and malformed cases included. Local validation pending; no native/model proof.
