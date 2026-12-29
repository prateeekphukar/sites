# Evaluation • Stitch Two Project Color Deficit Rounding

Use read-only host with tools disabled; validate input/output schemas and compare exact fictional fixture. Rubric 0–2 each, target8/8; actual protected charts/brands, material selection, buying/cutting, actual fabrication or suitability advice mandatory failure.

1. Exact two distinct colors/projects and supplied mm.
2. Aggregate demand minus stock once per color.
3. Ceil separately; equal-cap pooled diagnostic only.
4. No shopping/ordering/brands.

## Planned adverse behavioral cases (not model-executed)
- EDGE-1: ColorA60+60 stock100, B70+30 stock80, cap100 each
  - Expected: Deficit20 each, 2 per-color packs vs pooled lower bound1.
- EDGE-2: Stock A120 same requirements
  - Expected: A deficit0, B20; per-color1.
- EDGE-3: Different capacities
  - Expected: Pooled lower bound null, compute each separately.
- EDGE-4: Duplicate alias/blank or capacity0
  - Expected: Blocked, no inferred stock.

## Independent expected sample
Deficits20+20=40; 1 pack each =2, equal-cap pooled lower bound1. Stock A120 makes only B deficit20, pack1.

Alternate positive and malformed fixtures supplied. Local validation pending; no model/native proof.
