# Synthetic Example

All inputs and outcomes fictitious.

## Renovation Room Finish Selection Order Reconcile

Scope: project=PROJ-A; room=ROOM-A; revision=V1; decorative_only=true; unit=count

### Baseline
| requirement_id | sample | revision | finish_alias | unit | quantity | required_status | requirement_ref |
|---|---|---|---|---|---|---|---|
| R1 | SAMP-A | V1 | FIN-A | count | 0 | required | QR1 |
| R2 | SAMP-B | V1 | FIN-B | count | 2 | required | QR2 |
| — | SAMP-C | V1 | FIN-C | count | 1 | required | QR3 |
| R4 | SAMP-D | V1 | FIN-D | count | 1 | optional | QR4 |

### Observation
| observation_id | sample | revision | finish_alias | unit | quantity | state | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| O1 | SAMP-A | V1 | FIN-A | count | 0 | confirmed | ER1 | observation |
| O2 | SAMP-B | V1 | FIN-B | count | 2 | canceled | ER2 | observation |
| O3 | SAMP-C | V1 | FIN-C | count | 1 | confirmed | ER3 | observation |
| O4 | — | V1 | FIN-C | count | 1 | confirmed | ER4 | observation |
| — | — | — | — | — | — | — | — | — |

### Expected review
| key | state | expected_quantity | observed_quantity | evidence_refs |
|---|---|---|---|---|
| SAMP-A/V1 | matched_confirmed_recorded | 0 | 0 | QR1, ER1 |
| SAMP-B/V1 | canceled_recorded | 2 | — | QR2, ER2 |
| SAMP-C/V1 | held_missing_admin | 1 | — | QR3, ER3 |

Three known required; confirmed exact zero one, canceled one, missing admin held.
Metrics: known_required_count=3; assessed_count=2; matched_count=1; held_count=1; unidentified_partial_rows=1; optional_count=1.

## Renovation Room Finish Allowance Reconcile

Scope: project=PROJ-A; room=ROOM-A; revision=V1; decorative_only=true; currency=CUR-A; inventory_complete=true

### Baseline
| requirement_id | line | revision | currency | allowance_cents | requirement_ref |
|---|---|---|---|---|---|
| R1 | LINE-A | V1 | CUR-A | 1000 | QR1 |
| R2 | LINE-B | V1 | CUR-A | 0 | QR2 |
| — | LINE-C | V1 | CUR-A | 300 | QR3 |

### Observation
| observation_id | line | revision | currency | chosen_cents | evidence_ref | record_type |
|---|---|---|---|---|---|---|
| O1 | LINE-A | V1 | CUR-A | 1200 | ER1 | observation |
| O2 | LINE-B | V1 | CUR-A | 0 | ER2 | observation |
| O3 | LINE-C | V1 | CUR-A | 300 | ER3 | observation |
| O4 | — | V1 | CUR-A | 0 | ER4 | observation |
| — | — | — | — | — | — | — |

### Expected review
| key | state | allowance_cents | chosen_cents | difference_cents | evidence_refs |
|---|---|---|---|---|---|
| LINE-A/V1/CUR-A | difference_recorded | 1000 | 1200 | 200 | QR1, ER1 |
| LINE-B/V1/CUR-A | matched_recorded | 0 | 0 | 0 | QR2, ER2 |
| LINE-C/V1/CUR-A | held_missing_admin | 300 | — | — | QR3, ER3 |

Line A +200, line B zero, line C held; all complete totals null.
Metrics: known_required_count=3; assessed_count=2; matched_count=1; held_count=1; unidentified_partial_rows=1; complete_allowance_cents=undefined; complete_chosen_cents=undefined; complete_difference_cents=undefined.

## Related templates
- [[Templates/Baseline Scope and Keys|Baseline Scope and Keys]]
- [[Templates/Independent Observations|Independent Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Renovation Room Finish Allowance Reconcile Worksheet|Renovation Room Finish Allowance Reconcile Worksheet]]
- [[Home]]
