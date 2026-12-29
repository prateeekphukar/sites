---
kit_id: "stitch-two-project-color-deficit-rounding-room"
status: draft
review_date:
---
# Stitch Two Project Color Deficit Rounding Worksheet

> [!info] Compare synthetic per-color purchase-unit arithmetic diagnostics without shopping action.

## Explicit synthetic inputs
- scope_alias:
- project_a:
- project_b:
- colors:

## Review fields
- color_results:
- total_deficit_mm:
- per_color_pack_count:
- pooled_lower_bound:
- equal_capacity:

## Verification gate
- [ ] Fictional exactly two distinct project aliases and exactly two distinct compatible color aliases. Each row explicitly required project A/B and existing stock mm0..1,000,000, capacity positive integer1..1,000,000 (bounded here); no actual brand/material, buying recommendation or ordering. Duplicate color/project or malformed/unknown amount blocked, no zero inferred.
- [ ] For each color combine two requirements, deficit=max(0,reqA+reqB−stock) subtract shared stock once (not once per project). Pack_count=ceil(deficit/capacity) via integer ceil; zero deficit gives zero. Sum pack counts separately per color.
- [ ] Only when capacity equal, pooled lower-bound diagnostic ceil(sum deficits/common capacity); if unequal null. This is not an eligible plan because colors cannot be pooled. Report separate result per color, total deficit and pack count; no actual purchase or recommendations.

## Counterexamples
- ColorA60+60 stock100, B70+30 stock80, cap100 each: Deficit20 each, 2 per-color packs vs pooled lower bound1.
- Stock A120 same requirements: A deficit0, B20; per-color1.
- Different capacities: Pooled lower bound null, compute each separately.
- Duplicate alias/blank or capacity0: Blocked, no inferred stock.

## Links
- [[Templates/Stitch Thread Lot Single Source Capacity Worksheet|Stitch Thread Lot Single Source Capacity Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
