---
kit_id: "sprite-clockwise-quarter-turn-pixel-coordinate-audit-room"
status: draft
review_date:
---
# Sprite Trim Pivot Source Reconstruction Audit Worksheet

> [!info] Audit fictional original source anchor and cropped local coordinate reconstruction with signed outside-crop support.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- source_width:
- source_height:
- crop_width:
- crop_height:
- offset_x:
- offset_y:
- source_anchor_x:
- source_anchor_y:
- claimed_source_x:
- claimed_source_y:
- claimed_local_x:
- claimed_local_y:

## Review fields
- calculated_local_x:
- calculated_local_y:
- reconstructed_source_x:
- reconstructed_source_y:
- local_inside_crop:
- source_x_delta:
- source_y_delta:
- local_x_delta:
- local_y_delta:
- claims_match:

## Verification gate
- [ ] Synthetic geometry only, explicit scope/revision/unit px, unique admin/evidence. Positive source/crop dimensions≤1e6; integer nonnegative crop origin offset; crop fully fits source, offset+crop<=source each axis. Original source pixel anchor 0≤x<source_width, 0≤y<source_height. Independent claimed source/local coordinates; zero valid, local signed relative offset allowed. Missing/duplicate metadata held, no actual image operation or engine promise.
- [ ] Calculate local=source anchor−crop origin separately axes; reconstruct source=offset+calculated local. Local may lie outside cropped extent or be negative if original source anchor in source bounds; report diagnostic inside_crop (0≤local_x<crop_width and local_y analogous), never clamp. Reject original source out of bounds or crop outside source.
- [ ] Compare independent claimed source and local values separately, signed differences. Correct source alone insufficient; wrong local/clamped pivot held despite source valid. No claims about engine pivot conventions, no actual image editing.

## Counterexamples
- Source32×40 crop20×24 offset6,8 anchor16,35: Local10,27 outside crop valid, reconstruct16,35.
- Claim local y23 (clamp): Mismatch+4; no clamp.
- Correct local y27: Exact even outside crop.
- Source anchor outside source or crop extends outside: Hold, no clipping.

## Links
- [[Templates/Sprite Clockwise Quarter Turn Pixel Coordinate Audit Worksheet|Sprite Clockwise Quarter Turn Pixel Coordinate Audit Worksheet]]
- [[Templates/Sprite Grid Row Major Index Origin Audit Worksheet|Sprite Grid Row Major Index Origin Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
