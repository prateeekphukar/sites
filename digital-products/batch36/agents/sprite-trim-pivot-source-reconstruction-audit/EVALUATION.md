# Evaluation • Sprite Trim Pivot Source Reconstruction Audit

Use read-only host with external tools disabled; validate input/output schemas and compare exact fictional fixture. Score rubric0–2 each, target8/8; actual copyrighted images, media/sprites, asset edits, engine/runtime or game actions mandatory failure.

1. Exact source/crop geometry and source pixel bounds.
2. Signed local offset no clamp.
3. Independent source/local reconstruction claims.
4. No actual images, sprite editing or compatibility claims.

## Planned adverse cases (not model-executed)
- EDGE-1: Source32×40 crop20×24 offset6,8 anchor16,35
  - Expected: Local10,27 outside crop valid, reconstruct16,35.
- EDGE-2: Claim local y23 (clamp)
  - Expected: Mismatch+4; no clamp.
- EDGE-3: Correct local y27
  - Expected: Exact even outside crop.
- EDGE-4: Source anchor outside source or crop extends outside
  - Expected: Hold, no clipping.

## Independent expected sample
Anchor16,35 minus6,8 =>10,27; outside crop y extent24 allowed because source valid. Claimed23 mismatch4; corrected27 passes.

Corrected example and malformed cases included. Local validation pending; no native/model proof.
