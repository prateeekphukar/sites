---
kit_id: "quilt-binding-closed-loop-join-length-reconcile-room"
status: draft
review_date:
---
# Quilt Backing Panel Join Overlap Axis Audit Worksheet

> [!info] Compare synthetic three-panel joined axis dimensions, overlap and minimum height against independent claims and target.

## Explicit synthetic fields
- scope_alias:
- revision:
- admin_id:
- evidence:
- unit:
- panels:
- overlap_1:
- overlap_2:
- claimed_width:
- claimed_height:
- target_width:
- target_height:

## Review fields
- raw_width:
- total_overlap:
- net_width:
- net_height:
- width_claim_delta:
- height_claim_delta:
- width_target_surplus:
- height_target_surplus:
- claims_match:
- both_axes_meet:

## Verification gate
- [ ] Original synthetic exactly three distinct panel IDs with explicit positive integer dimensions W/H≤1e6 mm and unique independent evidence aliases. Explicit ordered adjacent overlap1/2 nonnegative integer, each overlap strictly less than both adjacent widths, sum overlap < middle panel width. Scope/revision admin/evidence explicit; duplicate/missing/invalid held, zero overlap explicit allowed. No actual pattern, fabric, cutting/assembly, material suitability or buying advice.
- [ ] Compute raw width=sum three panel widths; net width=raw−overlap1−overlap2. Net height=min three panel heights (common full height only). Bounds prevent overlapping both joins consuming whole middle. Do not sum heights or use maximum; no automatic orientation/rotation.
- [ ] Compare independent claimed width/height (calculated−claim), and separately target both axes (net−target; pass if both ≥0). Exact claims and both axes meet required; area or one axis insufficient. No actual panel instructions or real fit assurance.

## Counterexamples
- Widths500/400/300 heights900/920/910 overlaps20/30: Raw1200 net1150 height900.
- Claim1150×920, target1150×910: Height claim−20 and target−10; held despite width.
- Overlap equal adjacent width or sum≥middle: Invalid, held.
- Zero overlap explicit vs blank: Zero valid, missing held.

## Links
- [[Templates/Quilt Binding Closed Loop Join Length Reconcile Worksheet|Quilt Binding Closed Loop Join Length Reconcile Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
