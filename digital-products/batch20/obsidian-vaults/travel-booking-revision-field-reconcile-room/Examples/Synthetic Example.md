---
kit_id: "travel-booking-revision-field-reconcile-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Declared context

trip_alias=TRIP-A, earliest_observed=2027-01-05T00:00:00Z, cutoff=2027-01-06T00:00:00Z

### Required Bookings

| requirement_id | booking | type | revision | time_mode | start | end | reference_alias | expected_status | requirement_ref |
|---|---|---|---|---|---|---|---|---|---|
| R1 | BK-A | transport | V2 | timed | 2027-01-06T10:00:00+02:00 | 2027-01-06T12:00:00+02:00 | REF-A | confirmed | QR1 |
| R2 | BK-B | service | V2 | non_time | — | — | REF-B | confirmed | QR2 |
| — | BK-C | lodging | V2 | timed | 2027-01-06T15:00:00Z | 2027-01-07T09:00:00Z | REF-C | confirmed | QR3 |

### Observations

| observation_id | booking | type | revision | time_mode | start | end | reference_alias | recorded_status | observed_utc | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|---|---|
| O1 | BK-A | transport | V2 | timed | 2027-01-06T08:00:00Z | 2027-01-06T10:00:00Z | REF-A | confirmed | 2027-01-05T12:00:00Z | ER1 | observation |
| O2 | BK-B | service | V2 | non_time | — | — | REF-B | canceled | 2027-01-05T12:00:00Z | ER2 | observation |
| O3 | BK-C | lodging | V2 | timed | 2027-01-06T15:00:00Z | 2027-01-07T09:00:00Z | REF-C | confirmed | 2027-01-05T12:00:00Z | ER3 | observation |
| O4 | — | lodging | V2 | non_time | — | — | REF-D | unknown | 2027-01-05T12:00:00Z | ER4 | observation |
| — | — | — | — | — | — | — | — | — | — | — | — |

### Hand-calculated expected review

Two of three known booking keys comparable: normalized offset times match BK-A, BK-B explicit canceled differs.

| key | state | mismatched_fields | evidence_refs |
|---|---|---|---|
| BK-A/transport/V2 | matched_recorded | [] | ['QR1', 'ER1'] |
| BK-B/service/V2 | field_difference | ['status'] | ['QR2', 'ER2'] |
| BK-C/lodging/V2 | held_missing_admin | [] | ['QR3', 'ER3'] |

needs_user_approval=False, held_count=1, unidentified_partial_rows=1, known_required_count=3, assessed_count=2, matched_count=1. Null is not zero.

## Companion workflow: Travel Accommodation Night Coverage Audit

allow_zero_night=True

### Windows
| window_id | trip | group | start | end | scope_ref |
|---|---|---|---|---|---|
| W1 | TRIP-A | GROUP-A | 2027-01-06 | 2027-01-11 | WR1 |
| W2 | TRIP-B | GROUP-B | 2027-01-06 | 2027-01-06 | WR2 |
| — | TRIP-C | GROUP-C | 2027-01-06 | 2027-01-08 | WR3 |

### Lodging Observations
| booking_id | trip | group | start | end | status | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| B1 | TRIP-A | GROUP-A | 2027-01-06 | 2027-01-08 | confirmed | ER1 | booking_observation |
| B2 | TRIP-A | GROUP-A | 2027-01-07 | 2027-01-09 | confirmed | ER2 | booking_observation |
| B3 | TRIP-A | GROUP-A | 2027-01-10 | 2027-01-11 | confirmed | ER3 | booking_observation |
| B4 | — | GROUP-C | 2027-01-06 | 2027-01-08 | confirmed | ER4 | booking_observation |
| — | — | — | — | — | — | — | — |

TRIP-A five expected nights; union four covered, one gap and one overlapping. TRIP-B explicit zero-night. TRIP-C held.

| key | state | expected_nights | covered_nights | gap_nights | overlap_nights | evidence_refs |
|---|---|---|---|---|---|---|
| TRIP-A/GROUP-A/2027-01-06/2027-01-11 | coverage_conflict | 5 | 4 | 1 | 1 | ['WR1', 'ER1', 'ER2', 'ER3'] |
| TRIP-B/GROUP-B/2027-01-06/2027-01-06 | zero_night_recorded | 0 | 0 | 0 | 0 | ['WR2'] |
| TRIP-C/GROUP-C/2027-01-06/2027-01-08 | held_missing_admin | 2 | — | — | — | ['WR3'] |

## Related templates
- [[Templates/Required Bookings|Required Bookings]]
- [[Templates/Observations|Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Travel Accommodation Night Coverage Audit Worksheet|Travel Accommodation Night Coverage Audit Worksheet]]
- [[Home]]
