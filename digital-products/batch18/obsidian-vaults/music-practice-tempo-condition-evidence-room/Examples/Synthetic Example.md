---
kit_id: "music-practice-tempo-condition-evidence-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Declared context

cutoff=2027-01-06

### Targets

| target_id | exercise | section | revision | context | beat_unit | target_bpm | quality_min | target_ref |
|---|---|---|---|---|---|---|---|---|
| T1 | EX-A | SEC-A | V1 | CTX-A | BU-A | 100 | 3 | TR1 |
| T2 | EX-B | SEC-A | V1 | CTX-A | BU-A | 120 | 4 | TR2 |
| — | EX-C | SEC-B | V1 | CTX-A | BU-A | 90 | 2 | TR3 |

### Attempts

| attempt_id | exercise | section | revision | context | beat_unit | observed_bpm | quality | minutes | observed_date | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A1 | EX-A | SEC-A | V1 | CTX-A | BU-A | 105 | 4 | 0 | 2027-01-05 | ER1 | attempt |
| A2 | EX-B | SEC-A | V1 | CTX-A | BU-A | 115 | 4 | 10 | 2027-01-05 | ER2 | attempt |
| A3 | EX-C | SEC-B | V1 | CTX-A | BU-A | 95 | 3 | 5 | 2027-01-05 | ER3 | attempt |
| A4 | — | SEC-A | V1 | CTX-A | BU-A | 100 | 3 | 5 | 2027-01-05 | ER4 | attempt |
| — | — | — | — | — | — | — | — | — | — | — | — |

### Hand-calculated expected review

Two of three known targets comparable; one met and one not met; zero minutes explicitly recorded for EX-A.

| key | state | target_bpm | observed_bpm | quality | practice_minutes | evidence_refs |
|---|---|---|---|---|---|---|
| EX-A/SEC-A/V1/CTX-A/BU-A | target_met_recorded | 100 | 105 | 4 | 0 | ['TR1', 'ER1'] |
| EX-B/SEC-A/V1/CTX-A/BU-A | target_not_met_recorded | 120 | 115 | 4 | 10 | ['TR2', 'ER2'] |
| EX-C/SEC-B/V1/CTX-A/BU-A | held_missing_admin | 90 | — | — | — | ['TR3', 'ER3'] |

needs_user_approval=False, held_count=1, unidentified_partial_rows=1, known_target_count=3, comparable_count=2, met_count=1. Null is not zero.

## Companion workflow: Music Recital Running Order Duration Audit

event_revision=V1, window_s=360

### Planned Slots
| slot_id | slot | revision | position | duration_s | transition_s | plan_ref |
|---|---|---|---|---|---|---|
| S1 | SLOT-A | V1 | 1 | 180 | 20 | PR1 |
| S2 | SLOT-B | V1 | 2 | 120 | 0 | PR2 |
| S3 | SLOT-C | V1 | 3 | 0 | 10 | PR3 |

### Observed Slots
| observation_id | slot | revision | position | duration_s | transition_s | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | SLOT-A | V1 | 1 | 190 | 20 | OR1 | observation |
| O2 | SLOT-B | V1 | 2 | 110 | 0 | OR2 | observation |
| O3 | SLOT-C | V1 | 3 | 0 | 10 | OR3 | observation |
| O4 | — | V1 | 4 | 0 | 0 | OR4 | observation |
| — | — | — | — | — | — | — | — |

All three known slot keys individually comparable; one unidentified observation means whole event completeness remains unresolved.

| key | state | planned_total_s | observed_total_s | difference_s | evidence_refs |
|---|---|---|---|---|---|
| SLOT-A/V1 | comparable_recorded | 200 | 210 | 10 | ['PR1', 'OR1'] |
| SLOT-B/V1 | comparable_recorded | 120 | 110 | -10 | ['PR2', 'OR2'] |
| SLOT-C/V1 | comparable_recorded | 10 | 10 | 0 | ['PR3', 'OR3'] |

## Related templates
- [[Templates/Targets|Targets]]
- [[Templates/Attempts|Attempts]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Music Recital Running Order Duration Audit Worksheet|Music Recital Running Order Duration Audit Worksheet]]
- [[Home]]
