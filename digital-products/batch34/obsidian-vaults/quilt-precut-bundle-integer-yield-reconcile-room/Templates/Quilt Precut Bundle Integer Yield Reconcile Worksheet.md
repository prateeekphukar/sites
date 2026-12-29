---
kit_id: "quilt-precut-bundle-integer-yield-reconcile-room"
status: draft
review_date:
---
# Quilt Precut Bundle Integer Yield Reconcile Worksheet

> [!info] Audit supplied synthetic component stock integer bundle yield and claimed per-component leftovers.

## Explicit synthetic fields
- scope_alias:
- revision:
- admin_id:
- evidence:
- components:
- claimed_capacity:
- target_bundles:

## Review fields
- components:
- capacity:
- capacity_claim_delta:
- target_shortfall:
- claims_match:
- target_meets:

## Verification gate
- [ ] Exactly three distinct synthetic component aliases, stock whole0..1e6, required per bundle positive1..1e6, independent claimed leftover each whole0..1e6 and unique evidence, explicit claimed capacity and nonnegative target≤1e6. Scope/version/admin/evidence unique. Missing/duplicate/unknown/invalid held, zero explicit not unknown. No real quilt pattern, materials/cutting/fabrication or buying advice.
- [ ] Per component individual floor=floor(stock/required per bundle); complete bundle capacity=min three floors, not sum or average. Per component leftover=stock−capacity×required (capacity common actual complete bundle count, not individual floor). All nonnegative. Target shortfall=max(0,target−capacity).
- [ ] Compare claimed capacity and all three leftovers independently, signed calculated−claimed. Claims_match all exact; target_meets capacity≥target separately. Valid claim but overcapacity target held. No actual material selection, purchase or physical assembly.

## Counterexamples
- Stock11,9,17 required2,3,4: Floors5,3,4; min3; leftovers5,0,5.
- Target4 with exact claims3 + leftovers: Claim true but target shortfall1 held.
- Target3: All gates pass.
- Required per bundle0/duplicate alias/evidence or missing stock: Invalid, no invented component.

## Links
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
