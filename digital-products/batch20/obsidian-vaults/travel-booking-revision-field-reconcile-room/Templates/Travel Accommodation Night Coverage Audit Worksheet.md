---
kit_id: "travel-booking-revision-field-reconcile-room"
template_type: "travel-accommodation-night-coverage-audit-worksheet"
status: draft
review_date:
tags:
  - template/travel-booking-revision-field-reconcile-room
---
# Travel Accommodation Night Coverage Audit Worksheet

> [!info] Compare synthetic local-date lodging intervals with explicit confirmed booking evidence, without real booking advice.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
### Windows
| window_id | trip | group | start | end | scope_ref |
|---|---|---|---|---|---|
| | | | | | |

### Lodging Observations
| booking_id | trip | group | start | end | status | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Results
| key | state | expected_nights | covered_nights | gap_nights | overlap_nights | evidence_refs |
|---|---|---|---|---|---|---|
| | | | | | | |

## Verification gate
- [ ] 1. Synthetic trip and single group aliases; explicit local calendar dates half-open [start,end); date-night count end−start. No timezone/midnight guess, addresses, guests, actual itineraries, connection/safety/hotel recommendations, cancellation or booking actions. End>=start; allow zero-night only if allow_zero_night true and no conflicting booking observation.
- [ ] 2. Unique window logical key trip/group/start/end, unique admin/ref; overlapping baseline windows for same trip/group held. Known key missing admin stays held denominator, missing logical key partial separate, entirely null ignored. Duplicate key/admin/ref held.
- [ ] 3. Each observed booking must have unique admin/evidence, exact trip/group, local positive interval completely contained in exactly one declared window, explicit confirmed status and booking_observation type. Unconfirmed/canceled/unknown status held rather than count; duplicate/reused evidence, wrong scope, reversed/zero/outside interval or unknown type held. Unknown/unmatched observations separately. No clipping.
- [ ] 4. For otherwise valid scope sweep distinct date endpoints, each day with >=1 qualifying confirmed interval counted covered once, >=2 counted overlapped once, none gap; covered+gap=expected. Overlap indicates coverage_conflict (not accepted readiness), gap coverage_gap, otherwise complete. Valid zero-night with no conflicting booking gives zeros. If no observed booking in nonzero valid window, covered 0 gap all days (no booking inferred). Held covered/gap/overlap null. Report per scope no travel action.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
