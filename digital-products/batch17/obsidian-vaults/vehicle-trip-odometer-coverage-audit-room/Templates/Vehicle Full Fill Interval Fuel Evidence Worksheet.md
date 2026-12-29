---
kit_id: "vehicle-trip-odometer-coverage-audit-room"
template_type: "vehicle-full-fill-interval-fuel-evidence-worksheet"
status: draft
review_date:
tags:
  - template/vehicle-trip-odometer-coverage-audit-room
---
# Vehicle Full Fill Interval Fuel Evidence Worksheet

> [!info] Compare explicit full-fill anchors and intervening partial fill records for bounded synthetic volume/distance ratio.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
### Intervals
| interval_id | vehicle | version | distance_unit | volume_unit | opening_anchor | closing_anchor | opening_odometer | closing_odometer | reference_ref |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

### Fill Observations
| fill_id | vehicle | version | distance_unit | volume_unit | anchor | odometer | volume | fill_type | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | |

### Output review
| key | state | distance | included_volume | volume_per_distance | evidence_refs |
|---|---|---|---|---|---|
| | | | | | |

## Verification gate
- [ ] 1. Only synthetic vehicle alias, supplied exact unit labels distance km/mi and volume L/gal; integer nonnegative odometer, positive integer fill volume. Never convert, infer driving habits or recommend fuel/maintenance/tax. Distinct logical interval vehicle/version/unit pair/opening anchor/closing anchor; opening/closing anchors distinct, exact odometers declared; missing admin known held, absent logical key partial separate, blank ignored. Duplicate scope/ID/ref or overlapping intervals same scope held.
- [ ] 2. Each fill record type fill, unique fill ID/evidence and anchor, exact vehicle/version/units, valid volume >0 and odometer. Both anchors explicitly fill_type full, exact declared anchor aliases/odometers; all intermediate entries strictly within declared bounds, explicitly partial. Extra intermediate full, unknown type/status, duplicate/reused evidence, wrong units/version, missing record/anchor or conflicting readings hold. No automatic guessing whether tank full; missing partial evidence cannot be invented. Require inventory_complete explicitly true for this supplied record inventory; false holds each otherwise-known interval as held_incomplete_inventory, no ratio. This flag is a supplied assertion, not independent proof; report only supplied scope.
- [ ] 3. Distance=closing−opening. Nonpositive distance held_zero_distance for zero, held_bounds for reversed. Sum only closing full fill plus every verified intermediate partial; opening full fill is excluded from volume sum. No extrapolation. Ratio= included_volume / positive distance with label volume_unit/distance_unit; no ratio when held. Positive distance known on a held row can be displayed, included volume and ratio null.
- [ ] 4. Report one row per known distinct interval incl missing admin; no pooling or vehicle efficiency/maintenance claim. Unidentified partial rows separately. No actual account action, costs or payments.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
