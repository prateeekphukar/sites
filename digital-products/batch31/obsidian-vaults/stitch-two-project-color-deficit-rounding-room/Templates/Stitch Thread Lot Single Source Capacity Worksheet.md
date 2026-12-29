---
kit_id: "stitch-two-project-color-deficit-rounding-room"
status: draft
review_date:
---
# Stitch Thread Lot Single Source Capacity Worksheet

> [!info] Compare synthetic same-color lot capacities under explicit single-source or pooled arithmetic mode.

## Explicit synthetic inputs
- scope_alias:
- color_alias:
- unit:
- lot_a:
- lot_b:
- need:
- single_source_required:

## Review fields
- combined_unreserved:
- largest_single_lot:
- single_source_candidate_count:
- pooled_shortfall:
- single_source_shortfall:
- policy_shortfall:
- capacity_met:

## Verification gate
- [ ] Synthetic lot aliases same explicit fictional color/unit mm, exactly two distinct lot aliases with separately recorded unreserved lengths integer0..1,000,000, positive required need≤1,000,000, explicit single_source_required YES/NO. No real material/lot/brand, buying/cutting, matching color or quality advice. Duplicate/missing alias or amount invalid; no inferred zero.
- [ ] Combined diagnostic=sum unreserved, largest=max individual, candidate count=number of individual lots with length≥need. Pooled shortfall=max(0,need−combined); single-source shortfall=max(0,need−largest). If YES, policy_shortfall single-source and met only at least one candidate; if NO, policy_shortfall pooled and met if combined>=need. Never pick a lot or allocation.
- [ ] Show separate numeric diagnostics even mode NO, candidate count independent. Combined enough but no single lot cannot satisfy YES. No actual material selection, buying/cutting or compatibility guarantee.

## Counterexamples
- 60+40 need80 YES: Combined100 enough, max60, 0 candidate, shortfall20 hold.
- Same lengths need80 NO: Pooled capacity meets, still 0 single-source candidates.
- 80+40 need80 YES: Candidate1, shortfall0, pass without selection.
- Duplicate lot / missing mode / need0: Invalid, no default policy.

## Links
- [[Templates/Stitch Two Project Color Deficit Rounding Worksheet|Stitch Two Project Color Deficit Rounding Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
