# Uniform Box Grid Fit Estimator

**Practical use:** A small seller wants an initial comparison of rigid rectangular products inside a rectangular carton, before measuring and trying a real packing arrangement.

![Illustration](diagram.svg)

```sh
node run.mjs box-fit box-fit/sample.json
```

## Input

- `boxInteriorMm`: object with integer length, width, height from 1 through 100,000 mm. Use measured **inside** dimensions; do not use outside carton dimensions.
- `itemExteriorMm`: object with integer length, width, height from 1 through 100,000 mm. Include the actual item enclosure or individual protective packaging in these dimensions.
- `wallClearanceMm`: optional nonnegative integer 0–50,000 mm applied on both sides of every box axis; a usable axis must remain positive.
- `itemGapMm`: optional nonnegative integer 0–100,000 mm between neighboring products, independent of the wall clearance.
- `allowRotation`: optional boolean, true by default. True enumerates unique uniform axis orientations; false keeps the original item axes.

## Output and calculation

Usable dimensions = inside dimension minus twice the wall clearance. For each item orientation, per-axis count = floor((usable axis + gap)/(item axis + gap)); multiply counts for the orientation's uniform grid estimate. The best count's first enumerated orientation wins ties. The result preserves all evaluated orientations and item volume divided by usable volume, not shipping efficiency. A zero count is a genuine grid result, not an error.

The synthetic example uses a 300×200×160 mm interior, item 80×60×40 mm, 5 mm wall clearance and 2 mm between items. Usable dimensions: 290×190×150 mm, 8,265,000 mm³. Best uniform count: 27, approximately 62.72% usable volume occupied by items.

**Limitations:** No mixed rotations, irregular shapes, cushioning deformation, weight or stack-strength calculations, ventilation, leakage, load-bearing/routing or shipping compliance. No claim about structural integrity, package design, or actual fit; measure and physically trial ordinary packaging before a purchase.
