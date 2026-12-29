---
kit_id: "bread-inverse-total-mass-percentage-closure-audit-room"
status: draft
review_date:
---
# Bread Total Flour Basis Hydration Salt Audit Worksheet

> [!info] Audit synthetic full-component mass and flour-basis ratio calculations including explicitly recorded starter components.

## Explicit fictional inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- fresh_flour:
- fresh_water:
- starter_flour:
- starter_water:
- salt:
- claimed_total_flour:
- claimed_total_water:
- claimed_total_mass:
- claimed_hydration_bps:
- claimed_salt_bps:

## Review fields
- total_flour:
- total_water:
- total_mass:
- hydration_bps:
- salt_bps:
- added_only_hydration_bps:
- added_only_salt_bps:
- claim_deltas:
- claims_match:

## Verification gate
- [ ] Fictional arithmetic only; explicit scope/revision/unit g, unique admin/ref, recorded fresh flour/water plus separately given starter flour/water and salt each whole g0..1e6. Independent claimed totals and integer basis-point ratios. Missing not zero; invalid/duplicate/wrong unit held. No actual recipe, starter health, salt/hydration recommendations or food safety.
- [ ] Total flour=fresh+starter flour, total water=fresh+starter water, total mass=total flour+total water+salt. Total flour must positive for ratios; hydration floor(10000×total water/total flour), salt floor(10000×salt/total flour). Floor only after exact integer ratio. Added-only ratios diagnostic using fresh flour if >0, else null; never substitute. No decomposition guessed.
- [ ] Compare independent claimed total flour, total water, full total mass and both ratios, signed differences calculated−claimed. Even correct mass with added-only basis ratio held. No real preparation recommendations.

## Counterexamples
- Fresh F400 W280, SF50 SW50 salt9: TF450 TW330 mass789, H7333bp, salt200bp.
- Claims added-only7000/225: Full mass correct but ratio mismatches.
- Claims full7333/200: Both ratio and mass match.
- Total flour zero or blank component: Undefined ratio held; no inferred zero or denominator.

## Links
- [[Templates/Bread Inverse Total Mass Percentage Closure Audit Worksheet|Bread Inverse Total Mass Percentage Closure Audit Worksheet]]
- [[Templates/Bread Starter Hydration Substitution Equivalence Audit Worksheet|Bread Starter Hydration Substitution Equivalence Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
