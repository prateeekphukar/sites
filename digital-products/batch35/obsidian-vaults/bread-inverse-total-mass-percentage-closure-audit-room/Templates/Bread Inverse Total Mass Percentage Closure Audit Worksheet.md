---
kit_id: "bread-inverse-total-mass-percentage-closure-audit-room"
status: draft
review_date:
---
# Bread Inverse Total Mass Percentage Closure Audit Worksheet

> [!info] Audit exact inverse component percentages against a fictional total-mass record and individual claims.

## Explicit fictional inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- total_mass:
- hydration_bps:
- salt_bps:
- extra_bps:
- claimed_flour:
- claimed_water:
- claimed_salt:
- claimed_extra:

## Review fields
- flour:
- water:
- salt:
- extra:
- closure_total:
- claimed_total:
- component_deltas:
- claims_match:

## Verification gate
- [ ] Fictional record arithmetic, explicit unit g scope/revision unique admin/ref; given nonnegative whole total mass M≤1e6 and nonnegative supplied H/S/X bp≤1e6 each, all relative to flour, independent component claims. No actual recipe parameters suggested, no food prep/health/safety or purchases. Missing/invalid held, explicit zero valid.
- [ ] Solve F=M×10000/(10000+H+S+X) by exact integer division; require divisible. Compute W=F×H/10000, salt=F×S/10000, extra=F×X/10000 each require exact whole integer divisibility. Closure sum F+W+salt+extra=M, if any fraction/mismatch hold, no rounding allocation or recipe design.
- [ ] Compare each independent claim (calculated−claim), report claimed total diagnostic. Correct claimed sum alone insufficient if multiple components wrong. All exact required. No real formula/feeding/preparation instructions.

## Counterexamples
- M1800 H7000 S200 X800: F1000 W700 salt20 extra80, exact closure.
- Claims salt30 extra70, same total1800: Held per-component despite sum match.
- Correct20/80: All claims match.
- Any non-divisible component: Held, no rounding or redistribution.

## Links
- [[Templates/Bread Starter Hydration Substitution Equivalence Audit Worksheet|Bread Starter Hydration Substitution Equivalence Audit Worksheet]]
- [[Templates/Bread Total Flour Basis Hydration Salt Audit Worksheet|Bread Total Flour Basis Hydration Salt Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
