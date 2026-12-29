---
kit_id: "stitch-chart-page-rectangular-overlap-union-room"
status: draft
review_date:
---
# Stitch Chart Page Rectangular Overlap Union Worksheet

> [!info] Audit two supplied original fictional rectangles and claimed union within an abstract bounded grid.

## Explicit synthetic inputs
- scope_alias:
- width:
- height:
- page_a:
- page_b:
- claimed_union:

## Review fields
- area_a:
- area_b:
- intersection_area:
- union_area:
- uncovered_area:
- claimed_minus_calculated:
- claim_matches:
- full_coverage:

## Verification gate
- [ ] Synthetic abstract grid W/H integer1..1000; exactly two inclusive integer coordinate rectangles each x1≤x2 and y1≤y2 entirely 1..W,1..H; explicit claimed union area0..1,000,000. No actual chart/image or copyrighted pattern, print/cutting instructions. Reject reversed or out-of-bounds, no clipping to qualify.
- [ ] Calculate each rectangle area=(x2−x1+1)(y2−y1+1). Intersection width=max(0,min(x2A,x2B)−max(x1A,x1B)+1); analogous height. Intersection area product, union=areaA+areaB−intersection, uncovered=W×H−union. No summing overlap twice. Inclusive coordinates at shared boundary include same cell.
- [ ] Compare claimed_union−calculated, exact claim_matches; full_coverage only uncovered0, distinct gates. Claimed correct union may still leave uncovered cells. Return numeric results, no actual pattern/printing or layout claim.

## Counterexamples
- [1..6,1..4] +[5..10,1..4] 10×4: Area24 each, overlap8, union40 gap0.
- Second y2..4: Area18, overlap6, union36 gap4; claim40 mismatch.
- Set claim36 but gap remains: Claim matches true, full coverage false.
- Reversed/outside/unknown coordinate: Blocked, no clipping.

## Links
- [[Templates/Stitch Chart Center Half Cell Parity Worksheet|Stitch Chart Center Half Cell Parity Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
