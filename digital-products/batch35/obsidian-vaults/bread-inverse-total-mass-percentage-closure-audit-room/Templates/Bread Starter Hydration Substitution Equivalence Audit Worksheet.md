---
kit_id: "bread-inverse-total-mass-percentage-closure-audit-room"
status: draft
review_date:
---
# Bread Starter Hydration Substitution Equivalence Audit Worksheet

> [!info] Audit fictional starter component mass equivalence under two explicitly supplied ratios; no recipe instructions.

## Explicit fictional inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- original_starter_mass:
- old_hydration_bps:
- new_hydration_bps:
- old_fresh_water:
- claimed_new_starter_mass:
- claimed_new_fresh_water:

## Review fields
- original_flour:
- original_water:
- new_water:
- new_starter_mass:
- new_fresh_water:
- starter_claim_delta:
- water_claim_delta:
- claims_match:

## Verification gate
- [ ] Synthetic record-only scope/revision, unit g, unique admin/evidence, explicit nonnegative integer mass and hydration ratios in basis points (old/new water-to-flour, 0..1,000,000 bounded profile) and old fresh water. Missing/duplicate/invalid held; zero genuine only explicitly. No actual bread recipe, feeding suggestion, starter health, food safety or purchases.
- [ ] Decompose original starter exactly: F=mass×10000/(10000+old_hydration_bps). Require integer divisibility; W=mass−F. Preserve F in proposed record; new W=F×new_hydration_bps/10000 exact integer, new mass=F+new W. New fresh-water record=old fresh water+old W−new W, must nonnegative. Do not round or silently clip.
- [ ] Compare independent claimed new starter mass and claimed new fresh water (calculated−claim). Both exact required; original and new component totals diagnostic. Held if fractional decomposition/derived water or negative fresh-water residual; no real substitutions or food preparation guidance.

## Counterexamples
- S170 old7000bp, new10000bp: Old F100 W70, new W100 mass200.
- Old fresh water300, claim new300: Calculated270; delta−30 held.
- Same inputs with independent claim270: Both match.
- Fractional decomposition or negative derived fresh water: Held, no rounding/capping.

## Links
- [[Templates/Bread Inverse Total Mass Percentage Closure Audit Worksheet|Bread Inverse Total Mass Percentage Closure Audit Worksheet]]
- [[Templates/Bread Total Flour Basis Hydration Salt Audit Worksheet|Bread Total Flour Basis Hydration Salt Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
