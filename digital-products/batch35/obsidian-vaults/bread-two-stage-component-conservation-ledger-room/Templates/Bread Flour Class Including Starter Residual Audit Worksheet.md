---
kit_id: "bread-two-stage-component-conservation-ledger-room"
status: draft
review_date:
---
# Bread Flour Class Including Starter Residual Audit Worksheet

> [!info] Audit fictional total flour-class target proportions and starter-included residual records.

## Explicit fictional inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- total_flour_target:
- class_a_bps:
- starter_class_a:
- starter_class_b:
- claimed_target_a:
- claimed_target_b:
- claimed_fresh_a:
- claimed_fresh_b:
- claimed_fresh_total:

## Review fields
- target_a:
- target_b:
- fresh_a:
- fresh_b:
- fresh_total:
- target_a_delta:
- target_b_delta:
- fresh_a_delta:
- fresh_b_delta:
- fresh_total_delta:
- claims_match:

## Verification gate
- [ ] Fictional two arbitrary flour class aliases A/B, whole target T0..1e6 and supplied A proportion integer0..10000 bp, explicit starter A/B mass whole0..1e6, independent claims, unique evidence/scope/version and unit g. Missing not zero. No actual flour advice, recipe/preparation, starter health/food safety or purchasing.
- [ ] TargetA=T×A_bps/10000 exact integer required, targetB=T−targetA. FreshA=targetA−starterA; freshB=targetB−starterB, both nonnegative required separately; a negative class residual holds even combined total ample. Fresh total=freshA+freshB. No rounding/redistribution or swapping class labels.
- [ ] Compare independent target A/B, fresh A/B and fresh total. Exact total alone insufficient. Return signed deltas calculated−claimed; held if nondivisible/negative residual; no real recipe recommendation.

## Counterexamples
- T500 A3000bp starterA100 B50: Target150/350, fresh50/300 total350.
- Claim fresh100/250 same total: Class deltas−50/+50 held.
- StarterA160 B0 total ample: A residual−10 invalid even fresh total340.
- Fractional target share or blank: Hold, do not round.

## Links
- [[Templates/Bread Two Stage Component Conservation Ledger Worksheet|Bread Two Stage Component Conservation Ledger Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
