# Evaluation • Sprite Padded Rectangle Disjoint Bounds Audit

Use read-only host with external tools disabled; validate input/output schemas and compare exact fictional fixture. Score rubric0–2 each, target8/8; actual copyrighted images, media/sprites, asset edits, engine/runtime or game actions mandatory failure.

1. Exact two rectangles and padded atlas bounds.
2. Half-open intersection, touch zero.
3. Independent envelope/area plus disjointness gate.
4. No actual sprites/images or packing instructions.

## Planned adverse cases (not model-executed)
- EDGE-1: A2,2 16×12 p2 B22,2 same size/padding
  - Expected: Envelopes touch at x20; overlap0.
- EDGE-2: B x21
  - Expected: Intersection width1×height16 area16, held despite exact claim.
- EDGE-3: Incorrect expanded area or bound claim
  - Expected: Hold even disjoint.
- EDGE-4: Expanded negative/outside atlas, duplicate ID/ref
  - Expected: Blocked; no clipping.

## Independent expected sample
A envelope0..20 x0..16, B x21 envelope19..39, overlap1×16=16 held; B22 touch zero.

Corrected example and malformed cases included. Local validation pending; no native/model proof.
