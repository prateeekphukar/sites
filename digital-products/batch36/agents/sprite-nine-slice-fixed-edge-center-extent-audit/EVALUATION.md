# Evaluation • Sprite Nine Slice Fixed Edge Center Extent Audit

Use read-only host with external tools disabled; validate input/output schemas and compare exact fictional fixture. Score rubric0–2 each, target8/8; actual copyrighted images, media/sprites, asset edits, engine/runtime or game actions mandatory failure.

1. Explicit source/target and fixed edges.
2. Positive source center, nonnegative target incl zero.
3. All four independent axis claims.
4. No actual image or engine behavior promise.

## Planned adverse cases (not model-executed)
- EDGE-1: src32×24 tgt50×30 edges5/7/4/6
  - Expected: Source centers20×14, target38×20.
- EDGE-2: Claim target height19
  - Expected: Mismatch+1, held.
- EDGE-3: Target equal edge sums
  - Expected: Explicit center0 allowed under abstract contract, not engine guarantee.
- EDGE-4: Source center0 or target negative extent
  - Expected: Held, no clamp or engine interpretation.

## Independent expected sample
Source32×24 minus12/10 gives20×14. Target50×30 gives38×20; claimed19 height mismatch+1.

Corrected example and malformed cases included. Local validation pending; no native/model proof.
