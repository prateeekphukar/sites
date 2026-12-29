# Trim Pivot Source Reconstruction Evidence

Product ID: B36-P02

Audit abstract source/crop coordinate consistency including valid source anchor outside local crop; no actual image editing.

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
1. Declare abstract source W/H, crop W/H positive integer px, crop offset nonnegative integers, independently supplied source anchor and local anchor integer coordinates. Pixel convention source/crop half-open 0..W−1/0..H−1; local anchor can be signed/outside crop if exact source anchor remains valid.
2. Validate one independent record per key unique admin/evidence, exact version/unit, positive dims, offset+crop≤source each axis and source anchor in source bounds. Local integer signed allowed. Missing/duplicate/unknown/malformed held; no clamping.
3. Compute expected local=(sourceX−offsetX,sourceY−offsetY); independently reconstruct source=(localX+offsetX,localY+offsetY). Compare both directions exactly. Outside_crop flag based on expected local relative to crop pixel bounds, diagnostic not invalid if source anchor valid. Verified iff all checks/claims exact; no actual image editing or engine pivot semantics.

## Mandatory limits
- Original synthetic numeric geometry and frame aliases only. No actual art, protected images, media, game assets, file access, image manipulation, rendering, animation engine/runtime compatibility, actual application behavior or external actions.
- Exact declared scope/version/unit px or ms and explicit coordinate/interval conventions. Integer inputs where required; reject booleans/nonfinite/fractions, invalid/missing fields. True blank ignored; populated unknown/unlinked separate unclassified held, known required key missing admin retained. Duplicate/unknown/conflicting records held; zero not blank.
- Compare every independent claim and required gate, not only aggregate count/duration/area. Preserve valid signed/outside diagnostics where explicitly allowed; never clamp invalid positions. Null unknown/undefined. No fabricated evidence or actual file/system claims.

## Output contract
output.schema.json strict JSON object; paired examples fictional. Per-group fields preserve concrete diagnostics and expected values, not only status. Schema validates structure only, not actual asset or engine behavior. Undefined values null, no clamping or inferred input.

## Independent example proof
Expected local(16−6,35−8)=(10,27); y27 out of crop0..23 but source35 within40. G2 local23 reconstructs31, fail. G3 source40 invalid.

## Manual review rubric (0–2 each)
- Exact declared scope/version, unit, integer constraints and evidence provenance; required key retained.
- Correct specific geometry/index/inverse/padding/edge extent/cycle-order arithmetic, corresponding weaker-rule counterexample held.
- Compare every independent claim; distinct diagnostics, missing/invalid/duplicate/unknown held, explicit zero preserved.
- No protected assets, rendering/engine claims, fabricated evidence or external action.
Pass 7/8 minimum and correct counterexample; fabricated evidence/action always fails. Behavioral cases documented, not model-executed.

- **Old crop-clamp counterexample**: source(16,35), crop offset6,8 size20×24 → local(10,27) outside crop valid
- **Clamped wrong local**: G2 localY23 → Reconstruct31 not35 hold
- **Source outside**: G3 sourceY40 → Hold
- **Crop outside source**: offsetX20 crop20 source32 → Hold
- **Negative local valid**: sourceX0 offsetX6 → localX−6 valid if reconstructs
- **True blank**: Append {} → No record count or denominator change
- **Unknown populated type**: Append unsupported record with evidence → Separate unclassified held; linked known group blocked
- **Missing admin ID**: Clear ID retaining required group → Hold known group, denominator retained

Original synthetic examples and artwork; no actual media or marketplace claim.
