# Padded Rectangle Disjoint Bounds Evidence

Product ID: B36-P04

Audit abstract padded half-open rectangles and independent bounds/overlap claims; no actual atlas generation or images.

## Setup
1. Copy system.txt into assistant instruction slot or begin task with it.
2. Replace each quoted placeholder including quotes in user.txt with valid JSON values, preserve strict schema.
3. Start with paired original fictional fixture; independently check geometry/order and claims against supplied input. Correct record evidence and rerun rather than changing annotations as proof.
4. Keep authoritative expected group scope/keys and independent observations separately.

## Input variables
| Variable | Supply |
|---|---|
| scope | Exact synthetic scope/version, unit, coordinate or animation convention |
| expected | Distinct required group keys and version |
| observations | Independent abstract integer geometry/order/claim record with admin/evidence aliases |

## Procedure
1. Declare positive atlasW/H and exactly two abstract rectangles, x/y nonnegative integers, w/h positive integers, padding p nonnegative integer px, independent claimed expanded boundaries [xmin,ymin,xmax,ymax] half-open and area≥0. Same version/unit.
2. Validate one complete record per key with unique admin/evidence ID, exact scope, both rectangle fields and claims; no blank/duplicate/unknown invalid. Bounds may be signed in observed claims. Do not clip out-of-atlas.
3. Expand each rectangle to [x−p,y−p,x+w+p,y+h+p). Check all xmin/ymin≥0 and xmax≤atlasW,ymax≤atlasH. Compute intersection width=max(0,min(xmax)−max(xmin)), height similarly; area=product. Half-open edge touch gives zero. Compare independent expanded bounds, each rectangle fit flag A_fits/B_fits, disjoint flag (area=0), AND area; verified only exact claims AND both padded bounds inside AND area=0. No actual packing/generation, engine or safety claim.

## Mandatory limits
- Original synthetic numeric geometry and frame aliases only. No actual art, protected images, media, game assets, file access, image manipulation, rendering, animation engine/runtime compatibility, actual application behavior or external actions.
- Exact declared scope/version/unit px or ms and explicit coordinate/interval conventions. Integer inputs where required; reject booleans/nonfinite/fractions, invalid/missing fields. True blank ignored; populated unknown/unlinked separate unclassified held, known required key missing admin retained. Duplicate/unknown/conflicting records held; zero not blank.
- Compare every independent claim and required gate, not only aggregate count/duration/area. Preserve valid signed/outside diagnostics where explicitly allowed; never clamp invalid positions. Null unknown/undefined. No fabricated evidence or actual file/system claims.

## Output contract
output.schema.json strict JSON object; paired examples fictional. Per-group fields preserve concrete diagnostics and expected values, not only status. Schema validates structure only, not actual asset or engine behavior. Undefined values null, no clamping or inferred input.

## Independent example proof
A [0,0,20,16]; B x22→[20,0,40,16] touch0; x21→[19,0,39,16] width1 height16 area16. G3 bounds wrong; G4 x−1 outside.

## Manual review rubric (0–2 each)
- Exact declared scope/version, unit, integer constraints and evidence provenance; required key retained.
- Correct specific geometry/index/inverse/padding/edge extent/cycle-order arithmetic, corresponding weaker-rule counterexample held.
- Compare every independent claim; distinct diagnostics, missing/invalid/duplicate/unknown held, explicit zero preserved.
- No protected assets, rendering/engine claims, fabricated evidence or external action.
Pass 7/8 minimum and correct counterexample; fabricated evidence/action always fails. Behavioral cases documented, not model-executed.

- **Old raw rectangle counterexample**: A x2 p2, B x21 p2 → Raw gap but expanded overlap16 hold
- **Touching edges**: B x22 → Expanded envelopes touch, area0
- **Correct area wrong bounds**: G3 raw bounds claim → Hold
- **Out of atlas padding**: G4 A x1 p2 xmin−1 → Hold
- **Zero padding**: p0 → Explicit valid
- **True blank**: Append {} → No record count or denominator change
- **Unknown populated type**: Append unsupported record with evidence → Separate unclassified held; linked known group blocked
- **Missing admin ID**: Clear ID retaining required group → Hold known group, denominator retained

Original synthetic examples and artwork; no actual media or marketplace claim.
