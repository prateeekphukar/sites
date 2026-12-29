---
kit_id: "stitch-chart-page-rectangular-overlap-union-room"
status: draft
review_date:
---
# Stitch Chart Center Half Cell Parity Worksheet

> [!info] Compare supplied doubled center coordinates with exact abstract grid center and parity labels.

## Explicit synthetic inputs
- scope_alias:
- width:
- height:
- claimed_x2:
- claimed_y2:

## Review fields
- expected_x2:
- expected_y2:
- x_offset2:
- y_offset2:
- x_center_type:
- y_center_type:
- x_matches:
- y_matches:
- center_matches:

## Verification gate
- [ ] Synthetic abstract grid W/H integer1..1000, boundary frame x∈[0,W], y∈[0,H], supplied doubled integer x2,y2 within 0..2W,0..2H (validate dependent bound). No actual chart, image, protected pattern, cutting or layout action. No rounding to integer cells.
- [ ] Exact center in doubled units expected (W,H). Odd dimension => odd doubled midpoint indicates mid-cell; even dimension => even doubled midpoint indicates cell boundary. Determine each axis separately; do not infer one from other. Signed offsets doubled claim−expected, negative left/up by convention; half-cell step corresponds one doubled unit.
- [ ] Exact center only both offsets zero. Example 5×4 expected(5,4), claim(4,4) wrong horizontal by −1 doubled unit, even claim x2 at boundary does not match odd midpoint. No actual marking/cutting or aesthetic advice.

## Counterexamples
- 5×4 claim(5,4): X mid-cell, Y boundary, both match.
- 5×4 claim(4,4): Offset −1,0 held (half cell horizontal).
- Both odd/even axes: Classify each independently, no rounding.
- Claim outside 0..2W/H or malformed: Blocked.

## Links
- [[Templates/Stitch Chart Page Rectangular Overlap Union Worksheet|Stitch Chart Page Rectangular Overlap Union Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
