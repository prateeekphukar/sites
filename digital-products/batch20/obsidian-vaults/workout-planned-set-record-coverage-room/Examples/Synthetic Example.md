---
kit_id: "workout-planned-set-record-coverage-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Declared context

session_alias=SES-A, routine_revision=V1

### Expected Sets

| requirement_id | exercise | set_key | revision | category | status | requirement_ref |
|---|---|---|---|---|---|---|
| R1 | EX-A | SET-A | V1 | CAT-A | required | QR1 |
| R2 | EX-A | SET-B | V1 | CAT-A | required | QR2 |
| — | EX-B | SET-A | V1 | CAT-B | required | QR3 |
| R4 | EX-B | SET-B | V1 | CAT-B | optional | QR4 |

### Observed Sets

| observation_id | exercise | set_key | revision | state | reps | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | EX-A | SET-A | V1 | performed | 0 | ER1 | observation |
| O2 | EX-A | SET-B | V1 | skipped | 0 | ER2 | observation |
| O3 | EX-B | SET-A | V1 | performed | 5 | ER3 | observation |
| O4 | — | SET-A | V1 | performed | 3 | ER4 | observation |
| — | — | — | — | — | — | — | — |

### Hand-calculated expected review

Two of three known required sets have evidence, one performed and one skipped; one held admin; optional separate.

| key | state | reps | evidence_refs |
|---|---|---|---|
| EX-A/SET-A/V1 | performed_recorded | 0 | ['QR1', 'ER1'] |
| EX-A/SET-B/V1 | skipped_recorded | 0 | ['QR2', 'ER2'] |
| EX-B/SET-A/V1 | held_missing_admin | — | ['QR3', 'ER3'] |

needs_user_approval=False, held_count=1, unidentified_partial_rows=1, known_required_count=3, assessed_count=2, performed_count=1, optional_count=1. Null is not zero.

## Companion workflow: Workout External Load Volume Reconcile

session_alias=SES-A

### Reported Totals
| total_id | exercise | equipment | revision | mass_unit | reported_total | total_ref |
|---|---|---|---|---|---|---|
| T1 | EX-A | EQ-A | V1 | kg | 31 | TR1 |
| T2 | EX-B | EQ-B | V1 | lb | 15 | TR2 |

### Expected Sets
| requirement_id | exercise | equipment | revision | mass_unit | set_key | requirement_ref |
|---|---|---|---|---|---|---|
| R1 | EX-A | EQ-A | V1 | kg | SET-A | QR1 |
| R2 | EX-A | EQ-A | V1 | kg | SET-B | QR2 |
| — | EX-B | EQ-B | V1 | lb | SET-A | QR3 |

### Set Observations
| observation_id | exercise | equipment | revision | mass_unit | set_key | load | reps | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|
| O1 | EX-A | EQ-A | V1 | kg | SET-A | 10 | 3 | ER1 | observation |
| O2 | EX-A | EQ-A | V1 | kg | SET-B | 0 | 4 | ER2 | observation |
| O3 | EX-B | EQ-B | V1 | lb | SET-A | 5 | 3 | ER3 | observation |
| O4 | — | EQ-B | V1 | lb | SET-A | 5 | 3 | ER4 | observation |
| — | — | — | — | — | — | — | — | — | — |

EX-A reported 31, calculated 30 kg×reps, difference −1; EX-B held missing known set admin.

| key | state | required_set_count | verified_set_count | reported_total | calculated_total | difference | evidence_refs |
|---|---|---|---|---|---|---|---|
| EX-A/EQ-A/V1/kg | difference_recorded | 2 | 2 | 31 | 30 | -1 | ['TR1', 'ER1', 'ER2'] |
| EX-B/EQ-B/V1/lb | held_missing_admin | 1 | 0 | 15 | — | — | ['TR2', 'QR3', 'ER3'] |

## Related templates
- [[Templates/Expected Sets|Expected Sets]]
- [[Templates/Observed Sets|Observed Sets]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Workout External Load Volume Reconcile Worksheet|Workout External Load Volume Reconcile Worksheet]]
- [[Home]]
