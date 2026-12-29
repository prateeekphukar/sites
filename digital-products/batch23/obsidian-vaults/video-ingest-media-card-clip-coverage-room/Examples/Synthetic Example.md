# Synthetic Example

All inputs and records fictitious.

## Video Ingest Media Card Clip Coverage

Scope: production=PROD-A; shoot=SHOOT-A; card=CARD-A; revision=V1

### Baseline
| requirement_id | clip | card | revision | status | requirement_ref |
|---|---|---|---|---|---|
| R1 | CLIP-A | CARD-A | V1 | required | QR1 |
| R2 | CLIP-B | CARD-A | V1 | required | QR2 |
| — | CLIP-C | CARD-A | V1 | required | QR3 |
| R4 | CLIP-D | CARD-A | V1 | optional | QR4 |

### Observation
| capture_id | clip | card | revision | state | evidence_ref | record_type |
|---|---|---|---|---|---|---|
| O1 | CLIP-A | CARD-A | V1 | copied | ER1 | observation |
| O2 | CLIP-B | CARD-A | V1 | failed | ER2 | observation |
| O3 | CLIP-C | CARD-A | V1 | not_copied | ER3 | observation |
| O4 | — | CARD-A | V1 | copied | ER4 | observation |
| — | — | — | — | — | — | — |

### Expected review
| key | state | evidence_refs |
|---|---|---|
| CLIP-A/CARD-A/V1 | copied_recorded | QR1, ER1 |
| CLIP-B/CARD-A/V1 | failed_recorded | QR2, ER2 |
| CLIP-C/CARD-A/V1 | held_missing_admin | QR3, ER3 |

known_required_count=3; copied_count=1; assessed_count=2
Metrics: known_required_count=3; assessed_count=2; copied_count=1; held_count=1; unidentified_partial_rows=1; optional_count=1.

## Video Edit Source Range Duration Reconcile

Scope: production=PROD-A; revision=V1

### Baseline
| requirement_id | segment | clip | revision | source_duration_ms | requirement_ref |
|---|---|---|---|---|---|
| R1 | SEG-A | CLIP-A | V1 | 1000 | QR1 |
| R2 | SEG-B | CLIP-B | V1 | 2000 | QR2 |
| — | SEG-C | CLIP-C | V1 | 1000 | QR3 |

### Observation
| observation_id | segment | clip | revision | in_ms | out_ms | reported_duration_ms | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| O1 | SEG-A | CLIP-A | V1 | 0 | 400 | 400 | ER1 | observation |
| O2 | SEG-B | CLIP-B | V1 | 500 | 1000 | 450 | ER2 | observation |
| O3 | SEG-C | CLIP-C | V1 | 0 | 200 | 200 | ER3 | observation |
| O4 | — | CLIP-C | V1 | 0 | 100 | 100 | ER4 | observation |
| — | — | — | — | — | — | — | — | — |

### Expected review
| key | state | calculated_duration_ms | reported_duration_ms | difference_ms | evidence_refs |
|---|---|---|---|---|---|
| SEG-A/CLIP-A/V1 | matched_recorded | 400 | 400 | 0 | QR1, ER1 |
| SEG-B/CLIP-B/V1 | difference_recorded | 500 | 450 | 50 | QR2, ER2 |
| SEG-C/CLIP-C/V1 | held_missing_admin | — | — | — | QR3, ER3 |

out−in: 400 and 500; differences 0 and 50.
Metrics: known_required_count=3; assessed_count=2; matched_count=1; held_count=1; unidentified_partial_rows=1.

## Related templates
- [[Templates/Baseline Scope and Keys|Baseline Scope and Keys]]
- [[Templates/Independent Observations|Independent Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Video Edit Source Range Duration Reconcile Worksheet|Video Edit Source Range Duration Reconcile Worksheet]]
- [[Home]]
