# Clockwise Quarter Turn Pixel Coordinate Evidence

Product ID: B36-P03

Audit supplied abstract y-down pixel quarter-turn dimensions, absolute coordinate and inverse claims; no actual image or engine action.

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
1. Declare abstract source w/h positive integer px, local source u/v integer in 0..w−1/0..h−1, nonnegative integer packed origin, explicit clockwise 90° y-down zero-based pixel convention, independently claimed packed dims, absolute coordinates and inverse u/v.
2. Validate one complete independent record per key unique admin/evidence, exact version/unit, integer fields and source bounds; declared packed point must fit calculated packed dimensions for inverse check. Missing/duplicate/unknown/malformed held. No actual artwork or runtime coordinate semantics.
3. Compute packed width=h,height=w; forward local=(h−1−v,u); abs=(originX+localX,originY+localY). Independently take claimed abs minus origin to derive claimed local and inverse u=claimedLocalY, v=h−1−claimedLocalX if in bounds; out-of-bounds inverse null/held. Compare packed dimensions, expected abs, independent inverse claims and reconstructed inverse vs original u/v. All exact required, never treat h−v as correct for zero-based pixels.

## Mandatory limits
- Original synthetic numeric geometry and frame aliases only. No actual art, protected images, media, game assets, file access, image manipulation, rendering, animation engine/runtime compatibility, actual application behavior or external actions.
- Exact declared scope/version/unit px or ms and explicit coordinate/interval conventions. Integer inputs where required; reject booleans/nonfinite/fractions, invalid/missing fields. True blank ignored; populated unknown/unlinked separate unclassified held, known required key missing admin retained. Duplicate/unknown/conflicting records held; zero not blank.
- Compare every independent claim and required gate, not only aggregate count/duration/area. Preserve valid signed/outside diagnostics where explicitly allowed; never clamp invalid positions. Null unknown/undefined. No fabricated evidence or actual file/system claims.

## Output contract
output.schema.json strict JSON object; paired examples fictional. Per-group fields preserve concrete diagnostics and expected values, not only status. Schema validates structure only, not actual asset or engine behavior. Undefined values null, no clamping or inferred input.

## Independent example proof
h−1−v=0; localY=u1, abs10,21. G2 claim11,21 local1,1→inverse1,1, not original1,2. G3 correct abs but inverse claim wrong.

## Manual review rubric (0–2 each)
- Exact declared scope/version, unit, integer constraints and evidence provenance; required key retained.
- Correct specific geometry/index/inverse/padding/edge extent/cycle-order arithmetic, corresponding weaker-rule counterexample held.
- Compare every independent claim; distinct diagnostics, missing/invalid/duplicate/unknown held, explicit zero preserved.
- No protected assets, rendering/engine claims, fabricated evidence or external action.
Pass 7/8 minimum and correct counterexample; fabricated evidence/action always fails. Behavioral cases documented, not model-executed.

- **Old off-by-one counterexample**: w5 h3 u1 v2 origin10,20 claim abs11,21 → Expected10,21, inverse from claimed1,1 hold
- **Exact forward/inverse**: G1 → dims3×5 abs10,21 inverse1,2
- **Wrong inverse only**: G3 v claim1 → Hold
- **Out-of-bounds source**: u5 for w5 → Hold
- **Out-of-bounds packed claim**: absX13 with width3 → Hold inverse null
- **True blank**: Append {} → No record count or denominator change
- **Unknown populated type**: Append unsupported record with evidence → Separate unclassified held; linked known group blocked
- **Missing admin ID**: Clear ID retaining required group → Hold known group, denominator retained

Original synthetic examples and artwork; no actual media or marketplace claim.
