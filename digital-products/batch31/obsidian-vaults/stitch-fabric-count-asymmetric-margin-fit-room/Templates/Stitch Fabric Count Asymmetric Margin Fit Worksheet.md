---
kit_id: "stitch-fabric-count-asymmetric-margin-fit-room"
status: draft
review_date:
---
# Stitch Fabric Count Asymmetric Margin Fit Worksheet

> [!info] Check supplied synthetic stitch-area and asymmetric allowance arithmetic without cutting advice.

## Explicit synthetic inputs
- scope_alias:
- width_stitches:
- height_stitches:
- threads_per_inch:
- over_threads:
- left_mm:
- right_mm:
- top_mm:
- bottom_mm:
- piece_width_mm:
- piece_height_mm:

## Review fields
- base_width_mm:
- base_height_mm:
- required_width_mm:
- required_height_mm:
- width_surplus_mm:
- height_surplus_mm:
- width_fits:
- height_fits:
- fits:

## Verification gate
- [ ] Use fictional dimensions only: W/H stitch counts1..1000, threads per inch1..100, explicit over1 or2; left/right/top/bottom integer mm0..1000 and piece dimensions1..10000. No actual protected chart, fabric brands, buying/cutting or suitability advice. Reject malformed/noninteger/out-of-bound, no default over, no assumed rotation.
- [ ] Exact base axis whole mm ceiling(stitches×over×254/(count×10)), integer ceil division, not truncation or approximate conversion. Add asymmetric margins independently: required width=base width+left+right, height=base height+top+bottom. No margin pooling.
- [ ] Compare measured piece width and height separately, signed surpluses piece−required, fit only both≥0; area comparison not sufficient, no automatic rotation or cutting. Return exact rounded dimensions and axis flags.

## Counterexamples
- 100×60, count28 over2, margins20/30/10/30: Base182×109; required232×149.
- Piece231×150: Width −1, height +1; held despite extra height.
- Piece232×150: Width0 height+1, both fit.
- Missing over or invalid count/negative margin: Reject; no inferred dimensions.

## Links
- [[Templates/Stitch Continuous Strand Remnant Bundle Capacity Worksheet|Stitch Continuous Strand Remnant Bundle Capacity Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
