---
kit_id: "sprite-clockwise-quarter-turn-pixel-coordinate-audit-room"
status: draft
review_date:
---
# Sprite Clockwise Quarter Turn Pixel Coordinate Audit Worksheet

> [!info] Review fictional y-down quarter-turn local/absolute pixel mapping and inverse arithmetic.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- width:
- height:
- u:
- v:
- origin_x:
- origin_y:
- claimed_width:
- claimed_height:
- claimed_abs_x:
- claimed_abs_y:
- claimed_inverse_u:
- claimed_inverse_v:

## Review fields
- rotated_width:
- rotated_height:
- rotated_local_x:
- rotated_local_y:
- absolute_x:
- absolute_y:
- inverse_u:
- inverse_v:
- claim_deltas:
- claims_match:

## Verification gate
- [ ] Synthetic integer y-down pixel coordinate convention, positive W/H≤1e6, local pixel u,v with 0≤u<W, 0≤v<H; nonnegative supplied destination origin, exact scope/revision/unit px and unique admin/evidence. Claims independently supplied rotated dimensions, absolute coordinates and recovered source pixel. No actual images, rotation/render or game engine conventions promised. Invalid bounds or missing/duplicate metadata held.
- [ ] Clockwise quarter-turn abstract local mapping x'=H−1−v, y'=u. Rotated width=H, height=W. Absolute destination origin + rotated local. Recover inverse u=y', v=H−1−x' from calculated rotated local; check source bounds and equality original. No off-by-one using H−v, no corner-coordinate reinterpretation.
- [ ] Compare independent claimed rotated W/H, absolute x/y and inverse u/v exact; calculated minus claimed signed deltas. All exact required; no actual sprite asset rotation.

## Counterexamples
- 5×3 u1,v2 origin10,20: Dims3×5, local0,1 absolute10,21 inverse1,2.
- Claim abs11,21 (missing −1): Held x mismatch−1.
- Correct abs10,21: All claims exact.
- Invalid source pixel/u or origin missing: Hold, no clipping or coordinate convention inference.

## Links
- [[Templates/Sprite Grid Row Major Index Origin Audit Worksheet|Sprite Grid Row Major Index Origin Audit Worksheet]]
- [[Templates/Sprite Trim Pivot Source Reconstruction Audit Worksheet|Sprite Trim Pivot Source Reconstruction Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
