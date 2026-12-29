---
kit_id: "stitch-fabric-count-asymmetric-margin-fit-room"
status: draft
review_date:
---
# Stitch Continuous Strand Remnant Bundle Capacity Worksheet

> [!info] Audit synthetic continuous segment arithmetic with bundle size and pooled-only diagnostic.

## Explicit synthetic inputs
- scope_alias:
- remnants_mm:
- continuous_length_mm:
- bundle_size:
- request_bundles:

## Review fields
- individual_segments:
- segments_total:
- whole_bundles:
- pooled_bundles_diagnostic:
- pooled_leftover_mm:
- actual_leftover_mm:
- request_shortfall:
- request_met:

## Verification gate
- [ ] Only synthetic compatible single remnants, exactly three individually recorded integer mm0..1,000,000, required continuous segment length positive≤1,000,000, bundle size1..6 and explicit nonnegative requested bundles (bounded≤1,000,000 in this schema). No actual protected charts, cutting/tying, material suitability, purchases or instructions. Missing/invalid/extra remnant blocked, not assumed zero.
- [ ] Each remnant independently contributes floor(length_i / continuous_length) whole uninterrupted segments. Sum whole segments; bundle capacity=floor(sum segments / bundle_size). Remainder after hypothetical whole bundles=total raw length−whole_bundles×bundle_size×continuous length (includes unused whole segments and shorter remainders). Do not concatenate remnants.
- [ ] Pooled diagnostic only floor(sum raw lengths/(continuous length×bundle size)); pooled leftover raw sum minus pooled bundles×bundle length; never count this as eligible. Request shortfall=max(0,requested−whole bundles), met iff capacity≥request. No actual cutting instructions or feasibility guarantee.

## Counterexamples
- 40+40+40 length60 bundle2 request1: Each floor0, 0 bundles, pooled1 only, held.
- 120+0+0: Two actual segments, 1 bundle, meets request.
- Request0: Explicit no requested bundles valid, report capacity.
- Missing remnant, length0 or bundle size out of bound: Blocked; no joining/remnant pooling.

## Links
- [[Templates/Stitch Fabric Count Asymmetric Margin Fit Worksheet|Stitch Fabric Count Asymmetric Margin Fit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
