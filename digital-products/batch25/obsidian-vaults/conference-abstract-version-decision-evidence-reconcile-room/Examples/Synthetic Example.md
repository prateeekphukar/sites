# Synthetic Example

All inputs and outcomes fabricated.

## Conference Abstract Version Decision Evidence Reconcile

Scope: event=EVENT-A; track=TRACK-A; revision=V1

### Baseline
| requirement_id | abstract | revision | requirement_ref |
|---|---|---|---|
| R1 | ABS-A | V1 | QR1 |
| R2 | ABS-B | V1 | QR2 |
| R3 | ABS-C | V1 | QR3 |
| — | ABS-D | V1 | QR4 |

### Observations
| observation_id | abstract | revision | decision | receipt | evidence_ref | record_type |
|---|---|---|---|---|---|---|
| O1 | ABS-A | V1 | accepted | REC-A | ER1 | observation |
| O2 | ABS-B | V1 | declined | REC-B | ER2 | observation |
| O3 | ABS-C | V1 | pending | — | ER3 | observation |
| O4 | ABS-D | V1 | accepted | REC-D | ER4 | observation |
| O5 | — | V1 | pending | — | ER5 | observation |
| — | — | — | — | — | — | — |

### Expected review
| key | state | evidence_refs |
|---|---|---|
| ABS-A/V1 | accepted_recorded | QR1, REC-A, ER1 |
| ABS-B/V1 | declined_recorded | QR2, REC-B, ER2 |
| ABS-C/V1 | pending_recorded | QR3, ER3 |
| ABS-D/V1 | held_missing_admin | QR4, ER4 |

Three distinct explicit assessed decisions accepted1 declined1 pending1; one held admin.
Metrics: known_required_count=4; assessed_count=3; accepted_count=1; declined_count=1; pending_count=1; held_count=1; unidentified_partial_rows=1.

## Conference Poster Board Session Assignment Audit

Scope: event=EVENT-A; revision=V1

### Baseline
| requirement_id | session | board | poster | revision | requirement_ref |
|---|---|---|---|---|---|
| R1 | SES-A | BOARD-A | POST-A | V1 | QR1 |
| R2 | SES-A | BOARD-B | POST-B | V1 | QR2 |
| R3 | SES-B | BOARD-A | POST-A | V1 | QR3 |
| — | SES-B | BOARD-B | POST-C | V1 | QR4 |

### Observations
| observation_id | session | board | poster | revision | state | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | SES-A | BOARD-A | POST-A | V1 | confirmed | ER1 | observation |
| O2 | SES-A | BOARD-B | POST-A | V1 | confirmed | ER2 | observation |
| O3 | SES-B | BOARD-A | POST-A | V1 | confirmed | ER3 | observation |
| O4 | SES-B | BOARD-B | POST-C | V1 | withdrawn | ER4 | observation |
| O5 | — | BOARD-A | POST-B | V1 | confirmed | ER5 | observation |
| — | — | — | — | — | — | — | — |

### Expected review
| key | state | recorded_poster | evidence_refs |
|---|---|---|---|
| SES-A/BOARD-A/V1 | held_poster_conflict | — | QR1, ER1, ER2 |
| SES-A/BOARD-B/V1 | held_poster_conflict | — | QR2, ER1, ER2 |
| SES-B/BOARD-A/V1 | confirmed_recorded | POST-A | QR3, ER3 |
| SES-B/BOARD-B/V1 | held_missing_admin | — | QR4, ER4 |

SES-A double claimed POST-A holds both; SES-B reuse qualifies one; missing admin held.
Metrics: known_required_count=4; assessed_count=1; confirmed_count=1; held_count=3; unidentified_partial_rows=1.

## Related templates
- [[Templates/Baseline Scope and Keys|Baseline Scope and Keys]]
- [[Templates/Independent Observations|Independent Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Conference Poster Board Session Assignment Audit Worksheet|Conference Poster Board Session Assignment Audit Worksheet]]
- [[Home]]
