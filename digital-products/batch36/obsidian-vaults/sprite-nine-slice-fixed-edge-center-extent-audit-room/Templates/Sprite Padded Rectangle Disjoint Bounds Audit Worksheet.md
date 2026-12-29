---
kit_id: "sprite-nine-slice-fixed-edge-center-extent-audit-room"
status: draft
review_date:
---
# Sprite Padded Rectangle Disjoint Bounds Audit Worksheet

> [!info] Compare two synthetic padded half-open envelopes and actual intersection-area arithmetic.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- atlas_width:
- atlas_height:
- rectangles:
- claimed_overlap_area:

## Review fields
- envelopes:
- intersection_width:
- intersection_height:
- overlap_area:
- overlap_claim_delta:
- bounds_claims_match:
- claims_match:
- disjoint:

## Verification gate
- [ ] Synthetic atlas W/H positive integer≤1e6, exactly two distinct rectangle aliases, independent evidence, each origin x/y nonnegative, size positive, padding nonnegative (bounded≤1e6). Half-open [x,x+w)×[y,y+h), independent claims expanded left/top/right/bottom and area for both, overlap claim. Scope/revision/unit px/admin/evidence all explicit; duplicate or missing held. No actual image/padding operation, rendering or engine behavior.
- [ ] Expanded bounds left=x−p, top=y−p, right=x+w+p, bottom=y+h+p. Require entire expanded rectangle within atlas [0,W]×[0,H] endpoints, positive extents, no clipping. Area=(right−left)(bottom−top). Intersect half-open widths=max(0,min(rights)−max(lefts)), analogous heights, area product. Touch at shared edge width0 is disjoint even if intersection height positive.
- [ ] Compare each expanded bounds and area independent claims and total overlap claim; exact claims match separately from disjoint (overlap0). Overlap positive held under declared disjoint contract even recorded overlap correct. No actual atlas packing or image action.

## Counterexamples
- A2,2 16×12 p2 B22,2 same size/padding: Envelopes touch at x20; overlap0.
- B x21: Intersection width1×height16 area16, held despite exact claim.
- Incorrect expanded area or bound claim: Hold even disjoint.
- Expanded negative/outside atlas, duplicate ID/ref: Blocked; no clipping.

## Links
- [[Templates/Sprite Nine Slice Fixed Edge Center Extent Audit Worksheet|Sprite Nine Slice Fixed Edge Center Extent Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
