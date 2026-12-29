# Evaluation • Sprite Grid Row Major Index Origin Audit

Use read-only host with external tools disabled; validate input/output schemas and compare exact fictional fixture. Score rubric0–2 each, target8/8; actual copyrighted images, media/sprites, asset edits, engine/runtime or game actions mandatory failure.

1. Exact unit/scope/bounds and explicit zero index.
2. Complete cell count floor with internal gaps.
3. Zero-based row-major origin and complete cell bounds.
4. No actual image, sprite or engine claims.

## Planned adverse cases (not model-executed)
- EDGE-1: W70 H54 cell16×12 L2 R3 T1 B2 gaps1/2 index5
  - Expected: Usable65×51; cols3 rows3 cap9; row1 col2; x36 y15.
- EDGE-2: Claim y14
  - Expected: Mismatch +1; no actual placement.
- EDGE-3: Correct claim15
  - Expected: Exact all.
- EDGE-4: Margins exceed dimension or index≥capacity
  - Expected: Hold, no clipping or modulo wrap.

## Independent expected sample
Cols3 rows3 cap9; i5 row1 col2 x36 y15; claimed y14 mismatch+1; corrected15 passes.

Corrected example and malformed cases included. Local validation pending; no native/model proof.
