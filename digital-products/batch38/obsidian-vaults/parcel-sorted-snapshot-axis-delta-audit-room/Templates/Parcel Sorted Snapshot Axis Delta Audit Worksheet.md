---
kit_id: "parcel-sorted-snapshot-axis-delta-audit-room"
status: draft
review_date:
---
# Parcel Sorted Snapshot Axis Delta Audit Worksheet

> [!info] Compare two independently recorded synthetic dimension triples after ascending sort under explicit tolerance.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- snapshots:
- tolerance:
- claimed_deltas:
- claimed_max_delta:
- claimed_within:

## Review fields
- sorted_a:
- sorted_b:
- paired_abs_deltas:
- max_delta:
- within_tolerance:
- delta_claim_differences:
- max_claim_difference:
- flag_matches:
- claims_match:

## Verification gate
- [ ] Exactly two distinct snapshot IDs and independent evidence aliases (also distinct from scope evidence/admin), exact common scope/revision/mm. Each snapshot three positive integer axes≤10000, supplied nonnegative tolerance0..10000 and independent three claimed absolute differences, max, boolean within flag. Missing not zero, malformed/duplicate/conflicting scope held. No real carrier/dispute/packing or orientation advice.
- [ ] Sort each snapshot's triple ascending independently; pair first-with-first, second-with-second, third-with-third; each absolute delta=abs(sorted B_i−sorted A_i), max=max three. Within tolerance iff max≤explicit tolerance inclusive. Not matching row order, never infer physical orientation or shipment change.
- [ ] Compare all five independent claims: three deltas (calculate−claim), max, flag. Exact claims and within tolerance required; accurate outside tolerance remains held. Report sorted values and diagnostics, no actual dimensions verification or dispute.

## Counterexamples
- 100,200,300 vs302,199,101 tol2: Sorted B101,199,302; deltas1,1,2 max2 passes.
- Tolerance1, false claimed correctly: Claims exact but outside tolerance held.
- Axis order only changes: Sorted comparison zeros valid.
- Duplicate snapshot/evidence, wrong scope/unit: Held before arithmetic.

## Links
- [[Templates/Parcel Volume Interval Threshold Audit Worksheet|Parcel Volume Interval Threshold Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
