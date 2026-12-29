# Sprite Grid Row-Major Origin Evidence

Product ID: B36-P01

Audit supplied abstract rectangle grid capacity and indexed origin coordinates, no actual images or engine compatibility.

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
1. Declare abstract atlas W/H and cell W/H positive integer px, asymmetric L/R/T/B and gaps X/Y nonnegative integer px, zero-based index>=0, independent claimed cols/rows/capacity,row,col,x,y. Same version/unit; no actual sprite art/assets.
2. Validate exactly one complete record with unique admin/evidence ID, exact scope/version/unit, legal integer bounds and combined margins ≤ dimension. If usable axis too small for complete cell, capacity axis0. Missing/duplicate/unknown or malformed held. No partial cells counted.
3. Compute usable width=W−L−R, height=H−T−B; cols=floor((usableW+gapX)/(cellW+gapX)), rows similarly, capacity=cols×rows. With index<capacity and positive cols, row=floor(index/cols), col=index mod cols; x=L+col×(cellW+gapX), y=T+row×(cellH+gapY). Check complete cell inside usable bounds. Invalid index origin null, retain valid grid diagnostics.
4. Compare every claimed independent field including origin, not only capacity. Exact match verified; mismatch held. No actual extraction, runtime/engine compatibility or images.

## Mandatory limits
- Original synthetic numeric geometry and frame aliases only. No actual art, protected images, media, game assets, file access, image manipulation, rendering, animation engine/runtime compatibility, actual application behavior or external actions.
- Exact declared scope/version/unit px or ms and explicit coordinate/interval conventions. Integer inputs where required; reject booleans/nonfinite/fractions, invalid/missing fields. True blank ignored; populated unknown/unlinked separate unclassified held, known required key missing admin retained. Duplicate/unknown/conflicting records held; zero not blank.
- Compare every independent claim and required gate, not only aggregate count/duration/area. Preserve valid signed/outside diagnostics where explicitly allowed; never clamp invalid positions. Null unknown/undefined. No fabricated evidence or actual file/system claims.

## Output contract
output.schema.json strict JSON object; paired examples fictional. Per-group fields preserve concrete diagnostics and expected values, not only status. Schema validates structure only, not actual asset or engine behavior. Undefined values null, no clamping or inferred input.

## Independent example proof
usable65×51, floor66/17=3 floor53/14=3, cap9. i5→r1,c2 x2+34=36 y1+14=15. i9 invalid.

## Manual review rubric (0–2 each)
- Exact declared scope/version, unit, integer constraints and evidence provenance; required key retained.
- Correct specific geometry/index/inverse/padding/edge extent/cycle-order arithmetic, corresponding weaker-rule counterexample held.
- Compare every independent claim; distinct diagnostics, missing/invalid/duplicate/unknown held, explicit zero preserved.
- No protected assets, rendering/engine claims, fabricated evidence or external action.
Pass 7/8 minimum and correct counterexample; fabricated evidence/action always fails. Behavioral cases documented, not model-executed.

- **Old grid origin counterexample**: G2 ignores margins/gaps x32 y12 → Expected36,15 hold
- **Complete cell bounds**: W70 H54 margins etc → 3×3 capacity9
- **Index exactly capacity**: G3 i9 → Out of bounds hold origin null
- **Zero gap**: gapX/Y0 → Valid explicit zero
- **Missing margin**: L blank → Hold
- **True blank**: Append {} → No record count or denominator change
- **Unknown populated type**: Append unsupported record with evidence → Separate unclassified held; linked known group blocked
- **Missing admin ID**: Clear ID retaining required group → Hold known group, denominator retained

Original synthetic examples and artwork; no actual media or marketplace claim.
