---
kit_id: "parcel-sorted-snapshot-axis-delta-audit-room"
status: draft
review_date:
---
# Parcel Volume Interval Threshold Audit Worksheet

> [!info] Compare synthetic inclusive dimension intervals and threshold classification from exact min/max volume.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- lower:
- upper:
- threshold:
- claimed_min:
- claimed_max:
- claimed_classification:

## Review fields
- min_volume:
- max_volume:
- classification:
- min_delta:
- max_delta:
- classification_matches:
- claims_match:

## Verification gate
- [ ] Synthetic inclusive lower/upper dimensions, each positive integer mm≤10000, lower≤upper separately each axis; explicit positive volume threshold T≤1e12 cubic mm and independent min/max/classification claims. Strict scope/version/admin/evidence. Missing/duplicate/contradictory metadata held; no real carrier threshold/rates, fees, legal eligibility, actual packing or shipment.
- [ ] Because all dimensions positive, minimum possible geometric product=lower_x×lower_y×lower_z, max=upper_x×upper_y×upper_z. Classification BELOW if max<T; AT_OR_ABOVE if min≥T; otherwise STRADDLES (includes max==T while min<T, endpoint inclusive). Do not use average/nominal dimension or exclude threshold boundary.
- [ ] Compare independent min/max (calculated−claim) and exact classification. All claims exact required; STRADDLES is a valid classification not an inferred decision. No real carrier rules or actual shipping.

## Counterexamples
- lower10×20×30 upper11×21×31 T6500: Min6000 max7161 -> STRADDLES.
- T7162 vs T6000: BELOW at7162; AT_OR_ABOVE at6000.
- T7161 at max and min<T: STRADDLES, not BELOW.
- Lower>upper/missing evidence: Blocked, no reordering.

## Links
- [[Templates/Parcel Sorted Snapshot Axis Delta Audit Worksheet|Parcel Sorted Snapshot Axis Delta Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
