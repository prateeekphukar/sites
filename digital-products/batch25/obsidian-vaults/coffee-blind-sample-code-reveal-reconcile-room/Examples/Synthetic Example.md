# Synthetic Example

All inputs and outcomes fabricated.

## Coffee Blind Sample Code Reveal Reconcile

Scope: session=SESSION-A; key_version=V1

### Baseline
| requirement_id | round | code | version | expected_sample | requirement_ref |
|---|---|---|---|---|---|
| R1 | ROUND-A | CODE-A | V1 | SAMPLE-A | QR1 |
| R2 | ROUND-A | CODE-B | V1 | SAMPLE-B | QR2 |
| R3 | ROUND-B | CODE-A | V1 | SAMPLE-A | QR3 |
| — | ROUND-B | CODE-B | V1 | SAMPLE-C | QR4 |

### Observations
| observation_id | round | code | version | revealed_sample | state | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | ROUND-A | CODE-A | V1 | SAMPLE-A | revealed | ER1 | observation |
| O2 | ROUND-A | CODE-B | V1 | SAMPLE-A | revealed | ER2 | observation |
| O3 | ROUND-B | CODE-A | V1 | SAMPLE-A | revealed | ER3 | observation |
| O4 | ROUND-B | CODE-B | V1 | — | unrevealed | ER4 | observation |
| O5 | — | CODE-A | V1 | — | unrevealed | ER5 | observation |
| — | — | — | — | — | — | — | — |

### Expected review
| key | state | revealed_sample | evidence_refs |
|---|---|---|---|
| ROUND-A/CODE-A/V1 | held_sample_conflict | — | QR1, ER1, ER2 |
| ROUND-A/CODE-B/V1 | held_sample_conflict | — | QR2, ER1, ER2 |
| ROUND-B/CODE-A/V1 | matched_recorded | SAMPLE-A | QR3, ER3 |
| ROUND-B/CODE-B/V1 | held_missing_admin | — | QR4, ER4 |

ROUND-A competing revealed SAMPLE-A holds both; ROUND-B reuse exact one; missing admin held.
Metrics: known_required_count=4; assessed_count=1; matched_count=1; unrevealed_count=0; held_count=3; unidentified_partial_rows=1.

## Coffee Replicate Score Record Coverage Audit

Scope: session=SESSION-A; rubric_version=V1; sample_alias=SAMPLE-A; declared_required_count=3; inventory_complete=true

### Baseline
| requirement_id | replicate | reviewer_alias | version | requirement_ref |
|---|---|---|---|---|
| R1 | REP-A | REV-A | V1 | QR1 |
| R2 | REP-B | REV-B | V1 | QR2 |
| R3 | REP-C | REV-C | V1 | QR3 |

### Observations
| observation_id | replicate | reviewer_alias | version | ordinal_score | receipt | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | REP-A | REV-A | V1 | 0 | REC-A | ER1 | observation |
| O2 | REP-B | REV-B | V1 | 6 | REC-B | ER2 | observation |
| O3 | REP-C | REV-C | V1 | 9 | REC-C | ER3 | observation |
| — | — | — | — | — | — | — | — |

### Expected review
| key | state | ordinal_score | evidence_refs |
|---|---|---|---|
| REP-A/REV-A/V1 | score_recorded | 0 | QR1, REC-A, ER1 |
| REP-B/REV-B/V1 | score_recorded | 6 | QR2, REC-B, ER2 |
| REP-C/REV-C/V1 | score_recorded | 9 | QR3, REC-C, ER3 |

Complete scores 0+6+9=15; mean 5 across three invented replicates.
Metrics: known_required_count=3; assessed_count=3; held_count=0; unidentified_partial_rows=0; complete_score_sum=15; complete_mean=5.

## Related templates
- [[Templates/Baseline Scope and Keys|Baseline Scope and Keys]]
- [[Templates/Independent Observations|Independent Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Coffee Replicate Score Record Coverage Audit Worksheet|Coffee Replicate Score Record Coverage Audit Worksheet]]
- [[Home]]
