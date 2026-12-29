---
kit_id: "parcel-parent-child-gross-aggregation-audit-room"
status: draft
review_date:
---
# Parcel Piece Versus Group Max Claim Audit Worksheet

> [!info] Audit synthetic actual and dimension-proxy records under separate individual and pooled maximum operations.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- parcels:
- claimed_piece_max_sum:
- claimed_group_max:
- claimed_gap:

## Review fields
- piece_max_sum:
- group_max:
- gap:
- piece_claim_delta:
- group_claim_delta:
- gap_claim_delta:
- claims_match:

## Verification gate
- [ ] Exactly two distinct synthetic parcel aliases in same supplied scope/version/unit; explicit nonnegative integer actual and dimensional proxy values0..1e6 in same opaque unit, independent unique evidence per parcel distinct from scope evidence. Three independent claimed sums/gap. Missing not zero; malformed/duplicated alias/evidence held. No real carrier formula/weight/rate, fees, disputes, packing or shipment advice.
- [ ] Piece operation P=max(actualA,proxyA)+max(actualB,proxyB). Group diagnostic G=max(actualA+actualB,proxyA+proxyB); gap=P−G (never negative for nonnegative input). Need both operations computed, no selection of real carrier policy. Explicit zero valid.
- [ ] Compare P,G,gap independent claims calculated−claimed; using G for all would mask per-piece maxima. All exact required. No real charge/rate or shipment recommendation.

## Counterexamples
- (8,3),(2,9): Piece17, group12, gap5.
- Claim P12, G12 gap0: Held despite valid group number.
- Correct17,12,5: Matches.
- Duplicate alias/evidence or missing value: Held; no assumed zero.

## Links
- [[Templates/Parcel Parent Child Gross Aggregation Audit Worksheet|Parcel Parent Child Gross Aggregation Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
