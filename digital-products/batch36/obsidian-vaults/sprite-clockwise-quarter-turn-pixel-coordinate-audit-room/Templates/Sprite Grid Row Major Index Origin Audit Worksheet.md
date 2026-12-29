---
kit_id: "sprite-clockwise-quarter-turn-pixel-coordinate-audit-room"
status: draft
review_date:
---
# Sprite Grid Row Major Index Origin Audit Worksheet

> [!info] Audit fictional bounded abstract cell-grid counts and zero-based row-major origin arithmetic.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- width:
- height:
- cell_width:
- cell_height:
- left:
- right:
- top:
- bottom:
- gap_x:
- gap_y:
- index:
- claimed_cols:
- claimed_rows:
- claimed_capacity:
- claimed_row:
- claimed_col:
- claimed_x:
- claimed_y:

## Review fields
- usable_width:
- usable_height:
- columns:
- rows:
- capacity:
- row:
- column:
- x:
- y:
- claim_deltas:
- claims_match:

## Verification gate
- [ ] Synthetic abstract grid, no actual image/sprite/content, file or engine. Exact scope/revision/unit px, unique admin/evidence. Positive integer atlas W/H and cell W/H≤1e6, nonnegative margins and gaps≤1e6, explicit zero-based index/independent claims. Missing not zero; invalid bounds/duplicate metadata held.
- [ ] Usable width=W−left−right, height=H−top−bottom, nonnegative. Columns=floor((usable_width+gap_x)/(cell_width+gap_x)), rows analog. Capacity=cols×rows, require positive complete cells and index<capacity. row=floor(index/cols), col=index mod cols; x=left+col(cell_width+gap_x); y=top+row(cell_height+gap_y). Confirm complete cell lies within usable right/bottom boundaries; no partial cells counted.
- [ ] Compare independent claimed rows,cols,capacity,row,col,x,y, signed deltas calculated−claimed. All exact required, no real sprite extraction or engine behavior claim.

## Counterexamples
- W70 H54 cell16×12 L2 R3 T1 B2 gaps1/2 index5: Usable65×51; cols3 rows3 cap9; row1 col2; x36 y15.
- Claim y14: Mismatch +1; no actual placement.
- Correct claim15: Exact all.
- Margins exceed dimension or index≥capacity: Hold, no clipping or modulo wrap.

## Links
- [[Templates/Sprite Clockwise Quarter Turn Pixel Coordinate Audit Worksheet|Sprite Clockwise Quarter Turn Pixel Coordinate Audit Worksheet]]
- [[Templates/Sprite Trim Pivot Source Reconstruction Audit Worksheet|Sprite Trim Pivot Source Reconstruction Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
