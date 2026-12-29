---
kit_id: "quilt-sequential-border-dimension-provenance-room"
status: draft
review_date:
---
# Quilt Sequential Border Dimension Provenance Worksheet

> [!info] Compare each independently claimed tier dimension to sequential synthetic axis arithmetic.

## Explicit synthetic fields
- scope_alias:
- revision:
- admin_id:
- evidence:
- unit:
- base_width:
- base_height:
- tiers:

## Review fields
- tier_results:
- final_width:
- final_height:
- claims_match:

## Verification gate
- [ ] Synthetic positive base width/height whole mm≤1,000,000, explicit unit mm, exactly two ordered tiers sequence1 then2, distinct tier ID and distinct evidence (not reused admin/scope evidence), each L/R/T/B nonnegative integer mm≤1,000,000. Independent claimed W/H positive for both tiers bounded by 5,000,000. No real quilt/art, cutting/material/assembly or purchasing instructions. Missing/duplicate/reversed sequence/wrong unit held.
- [ ] Tier1 W1=baseW+L1+R1, H1=baseH+T1+B1. Tier2 W2=W1+L2+R2, H2=H1+T2+B2. Use calculated prior dimensions, not prior claim, so wrong first claim cannot accidentally alter second. Explicit zero margins valid; blank missing.
- [ ] Compare both claimed W/H at each tier, signed calculated−claimed. Final dimensions alone insufficient; every tier axis must match independent claims with evidence. Return intermediate provenance and final total; no real assembly or cutting.

## Counterexamples
- 1000×800 then10/20/30/40 then5/15/25/35: Tier1 1030×870; tier2 1050×930.
- Tier1 claim1000×800, final exact: Held despite correct final; deltas30/70 at tier1.
- All margins0 explicitly: No change valid; missing margin held.
- Duplicate evidence/tier ID or reversed sequence: Blocked, don't reorder or infer.

## Links
- [[Templates/Quilt Block Grid Checkerboard Parity Audit Worksheet|Quilt Block Grid Checkerboard Parity Audit Worksheet]]
- [[Templates/Quilt Sashing Segment Cornerstone Count Audit Worksheet|Quilt Sashing Segment Cornerstone Count Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
