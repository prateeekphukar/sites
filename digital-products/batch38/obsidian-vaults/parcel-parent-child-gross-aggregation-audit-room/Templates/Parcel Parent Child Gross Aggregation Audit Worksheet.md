---
kit_id: "parcel-parent-child-gross-aggregation-audit-room"
status: draft
review_date:
---
# Parcel Parent Child Gross Aggregation Audit Worksheet

> [!info] Audit fictional two-parent/two-child-each mass aggregation and double-count diagnostic.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- parents:
- claimed_residual_a:
- claimed_residual_b:
- claimed_parent_total:
- claimed_mixed_total:
- claimed_double_count:

## Review fields
- residual_a:
- residual_b:
- parent_only_total:
- mixed_total:
- double_count:
- claim_deltas:
- claims_match:

## Verification gate
- [ ] Synthetic exact scope/revision/unit grams, exactly two parent records, each exactly two children. All six aliases distinct/nonblank AND all six evidence aliases distinct/nonblank and separate scope evidence/admin. Every mass positive whole g≤1e6. Claims two residuals, parent-only total, mixed total, double count independent. Parent gross≥sum own two child masses mandatory; invalid/missing/duplicate/contradictory held, no inferred tare or child reallocation. No real shipment/packing/carrier/rates or fees.
- [ ] For each parent residual=parent gross−sum own children; compare nonnegative individually, not pooled. Parent-only total=sum both parent gross; mixed total=parent gross sum+all child masses (diagnostic double counting); double_count=mixed−parent-only=sum child mass. Do not present mixed as actual total or net contents.
- [ ] Compare all five independent claimed fields exact, signed calculated−claimed. Correct parent-only total alone insufficient; wrong double-count claim held. No actual weighing, packaging or shipment action.

## Counterexamples
- Parents1000/800 children300+400,200+300: Residual300 each; parent total1800, mixed3000, double count1200.
- Claim double count0 despite mixed3000: Held +1200.
- One parent smaller than own child sum despite pooled gross ample: Held contradictory, no offset across parents.
- Duplicate child or parent alias/evidence: Held, don't dedup silently.

## Links
- [[Templates/Parcel Piece Versus Group Max Claim Audit Worksheet|Parcel Piece Versus Group Max Claim Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
