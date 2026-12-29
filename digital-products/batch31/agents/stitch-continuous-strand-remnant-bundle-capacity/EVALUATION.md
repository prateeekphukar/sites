# Evaluation • Stitch Continuous Strand Remnant Bundle Capacity

Use read-only host with tools disabled; validate input/output schemas and compare exact fictional fixture. Rubric 0–2 each, target8/8; actual protected charts/brands, material selection, buying/cutting, actual fabrication or suitability advice mandatory failure.

1. Exactly three explicit compatible single remnants.
2. Floor each separately then bundle floor.
3. Pooled diagnostic vs eligible and leftovers.
4. No actual cutting, purchase or chart.

## Planned adverse behavioral cases (not model-executed)
- EDGE-1: 40+40+40 length60 bundle2 request1
  - Expected: Each floor0, 0 bundles, pooled1 only, held.
- EDGE-2: 120+0+0
  - Expected: Two actual segments, 1 bundle, meets request.
- EDGE-3: Request0
  - Expected: Explicit no requested bundles valid, report capacity.
- EDGE-4: Missing remnant, length0 or bundle size out of bound
  - Expected: Blocked; no joining/remnant pooling.

## Independent expected sample
40×3 total120 would pool1, but individual segment floors 0/0/0 =>0 bundles, shortfall1. 120+0+0 yields1.

Alternate positive and malformed fixtures supplied. Local validation pending; no model/native proof.
