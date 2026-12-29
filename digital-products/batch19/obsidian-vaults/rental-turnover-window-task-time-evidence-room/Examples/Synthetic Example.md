---
kit_id: "rental-turnover-window-task-time-evidence-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Declared context

property_alias=PROP-A, turnover_alias=TURN-A, revision=V1, window_start=2027-01-06T10:00:00Z, window_end=2027-01-06T12:00:00Z

### Required Tasks

| requirement_id | task | revision | resource | requirement_ref |
|---|---|---|---|---|
| R1 | TASK-A | V1 | RES-A | QR1 |
| R2 | TASK-B | V1 | RES-A | QR2 |
| R3 | TASK-C | V1 | RES-B | QR3 |
| — | TASK-D | V1 | RES-C | QR4 |

### Task Observations

| observation_id | task | revision | resource | start_utc | end_utc | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | TASK-A | V1 | RES-A | 2027-01-06T10:00:00Z | 2027-01-06T10:30:00Z | ER1 | observation |
| O2 | TASK-B | V1 | RES-A | 2027-01-06T10:20:00Z | 2027-01-06T10:40:00Z | ER2 | observation |
| O3 | TASK-C | V1 | RES-B | 2027-01-06T10:20:00Z | 2027-01-06T10:50:00Z | ER3 | observation |
| O4 | TASK-D | V1 | RES-C | 2027-01-06T10:50:00Z | 2027-01-06T11:00:00Z | ER4 | observation |
| O5 | — | V1 | RES-C | 2027-01-06T10:50:00Z | 2027-01-06T11:00:00Z | ER5 | observation |
| — | — | — | — | — | — | — | — |

### Hand-calculated expected review

TASK-C documented 1800 seconds; TASK-A/B overlap same resource, TASK-D known missing admin; aggregate null.

| key | state | duration_s | evidence_refs |
|---|---|---|---|
| TASK-A/V1 | held_resource_overlap | — | ['QR1', 'ER1', 'ER2'] |
| TASK-B/V1 | held_resource_overlap | — | ['QR2', 'ER1', 'ER2'] |
| TASK-C/V1 | documented_interval | 1800 | ['QR3', 'ER3'] |
| TASK-D/V1 | held_missing_admin | — | ['QR4', 'ER4'] |

needs_user_approval=False, held_count=3, unidentified_partial_rows=1, known_required_count=4, documented_count=1, complete_required_evidence=False. Null is not zero.

## Companion workflow: Rental Linen State Count Reconcile



### Snapshots
| snapshot_id | property | revision | linen_kind | unit | declared_total | snapshot_ref |
|---|---|---|---|---|---|---|
| S1 | PROP-A | V1 | LIN-A | piece | 10 | SR1 |
| S2 | PROP-A | V1 | LIN-B | piece | 5 | SR2 |
| — | PROP-B | V1 | LIN-C | piece | 4 | SR3 |

### Bucket Observations
| bucket_id | property | revision | linen_kind | unit | state | quantity | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| B1 | PROP-A | V1 | LIN-A | piece | available_clean | 4 | ER1 | bucket |
| B2 | PROP-A | V1 | LIN-A | piece | in_use | 3 | ER2 | bucket |
| B3 | PROP-A | V1 | LIN-A | piece | away_laundry | 3 | ER3 | bucket |
| B4 | PROP-A | V1 | LIN-A | piece | withdrawn | 0 | ER4 | bucket |
| B5 | PROP-A | V1 | LIN-B | piece | available_clean | 2 | ER5 | bucket |
| B6 | PROP-A | V1 | LIN-B | piece | in_use | 2 | ER6 | bucket |
| B7 | PROP-A | V1 | LIN-B | piece | away_laundry | 1 | ER7 | bucket |
| B8 | PROP-B | V1 | LIN-C | piece | available_clean | 4 | ER8 | bucket |
| B9 | — | V1 | LIN-C | piece | withdrawn | 0 | ER9 | bucket |
| — | — | — | — | — | — | — | — | — |

LIN-A four evidenced buckets total 10 including explicit zero; LIN-B missing withdrawn, LIN-C missing admin held.

| key | state | declared_total | verified_bucket_count | recorded_sum | difference | evidence_refs |
|---|---|---|---|---|---|---|
| PROP-A/V1/LIN-A/piece | matched_recorded | 10 | 4 | 10 | 0 | ['SR1', 'ER1', 'ER2', 'ER3', 'ER4'] |
| PROP-A/V1/LIN-B/piece | held_missing_bucket | 5 | 3 | — | — | ['SR2', 'ER5', 'ER6', 'ER7'] |
| PROP-B/V1/LIN-C/piece | held_missing_admin | 4 | 0 | — | — | ['SR3', 'ER8'] |

## Related templates
- [[Templates/Required Tasks|Required Tasks]]
- [[Templates/Task Observations|Task Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Rental Linen State Count Reconcile Worksheet|Rental Linen State Count Reconcile Worksheet]]
- [[Home]]
