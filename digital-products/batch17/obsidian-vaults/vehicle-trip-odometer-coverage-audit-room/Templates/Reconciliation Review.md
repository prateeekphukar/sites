---
kit_id: "vehicle-trip-odometer-coverage-audit-room"
template_type: "reconciliation-review"
status: draft
review_date:
tags:
  - template/vehicle-trip-odometer-coverage-audit-room
---
# Reconciliation Review

> [!info] Review only supplied evidence and explicit calculations.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| key | state | declared_distance | covered_distance | gap_distance | overlap_distance | zero_trip_count | evidence_refs |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

known_interval_count:  
assessed_count:  
held_count:  
unidentified_partial_rows:  

## Verification gate
- [ ] Sweep endpoints: segment count 0 gap, >=1 union, >=2 overlap.
- [ ] Covered+gap=declared; count overlap distance once; report zero-trip count separately.
- [ ] No mileage/tax or actual driving advice.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Intervals|Intervals]]
- [[Templates/Trip Observations|Trip Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Vehicle Full Fill Interval Fuel Evidence Worksheet|Vehicle Full Fill Interval Fuel Evidence Worksheet]]
- [[Home]]
