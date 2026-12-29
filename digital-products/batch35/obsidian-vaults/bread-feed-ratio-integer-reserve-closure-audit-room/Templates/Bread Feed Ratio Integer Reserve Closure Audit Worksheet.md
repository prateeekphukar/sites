---
kit_id: "bread-feed-ratio-integer-reserve-closure-audit-room"
status: draft
review_date:
---
# Bread Feed Ratio Integer Reserve Closure Audit Worksheet

> [!info] Audit supplied fictional proportional mass components and explicit use/reserve/leftover record closure only.

## Explicit fictional inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- total_mass:
- ratio_a:
- ratio_b:
- ratio_c:
- use_mass:
- reserve_mass:
- claimed_a:
- claimed_b:
- claimed_c:
- claimed_leftover:

## Review fields
- component_a:
- component_b:
- component_c:
- component_total:
- leftover:
- a_delta:
- b_delta:
- c_delta:
- leftover_delta:
- claims_match:

## Verification gate
- [ ] Fictional record-only proportional mass, unit g scope/revision unique admin/evidence, explicit nonnegative whole total≤1e6, three positive whole ratio terms1..1000 (bounded schema), explicit use/reserve0..1e6 and independent component/leftover claims. No actual starter feeding recipe, timing, ingredient preparation, food safety, health or purchases. Missing not zero; duplicate/invalid metadata held.
- [ ] Denominator ratio_a+ratio_b+ratio_c. Each component total×ratio_i/denominator must exact integer (divisible), no fractional rounding, require sum components exactly total. Independently leftover=total−use−reserve; if use+reserve>total hold, no clipping. Reserve explicit not same as leftover; do not infer use/reserve from ratio.
- [ ] Compare each component and leftover claim signed calculated−claimed. All exact required; summed claims or correct ratio alone insufficient if leftover wrong. No actual feeding, storage, recipe or food guidance.

## Counterexamples
- T250 ratio1:2:2, use180 reserve50: Exact components50/100/100; leftover20.
- Claim leftover0: Held +20 despite exact component claims.
- Claim leftover20: All exact.
- T not divisible or use+reserve>T: Held, no rounding/negative capacity.

## Links
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
