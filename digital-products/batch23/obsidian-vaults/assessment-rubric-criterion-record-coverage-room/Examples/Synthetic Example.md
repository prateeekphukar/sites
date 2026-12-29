# Synthetic Example

All inputs and records fictitious.

## Assessment Rubric Criterion Record Coverage

Scope: exercise=EX-A; rubric_revision=V1; exempt_allowed=false

### Baseline
| requirement_id | criterion | revision | max_points | requirement_ref |
|---|---|---|---|---|
| R1 | CRIT-A | V1 | 5 | QR1 |
| R2 | CRIT-B | V1 | 3 | QR2 |
| — | CRIT-C | V1 | 2 | QR3 |

### Observation
| observation_id | criterion | revision | status | recorded_score | evidence_ref | record_type |
|---|---|---|---|---|---|---|
| O1 | CRIT-A | V1 | recorded | 0 | ER1 | observation |
| O2 | CRIT-B | V1 | recorded | 3 | ER2 | observation |
| O3 | CRIT-C | V1 | not_scored | — | ER3 | observation |
| O4 | — | V1 | recorded | 1 | ER4 | observation |
| — | — | — | — | — | — | — |

### Expected review
| key | state | max_points | recorded_score | evidence_refs |
|---|---|---|---|---|
| CRIT-A/V1 | score_recorded | 5 | 0 | QR1, ER1 |
| CRIT-B/V1 | score_recorded | 3 | 3 | QR2, ER2 |
| CRIT-C/V1 | held_missing_admin | 2 | — | QR3, ER3 |

Two qualifying scores 0 and 3, missing admin prevents aggregate; both totals null.
Metrics: known_required_count=3; scored_count=2; held_count=1; unidentified_partial_rows=1; complete_recorded_points=undefined; complete_max_points=undefined.

## Gradebook Category Weight Allocation Audit

Scope: config=CONFIG-A; revision=V1

### Baseline
| requirement_id | category | revision | weight_percent | status | requirement_ref |
|---|---|---|---|---|---|
| R1 | CAT-A | V1 | 60.00 | required | QR1 |
| R2 | CAT-B | V1 | 40.00 | required | QR2 |
| R3 | CAT-C | V1 | 0.00 | required | QR3 |
| R4 | CAT-D | V1 | 10.00 | optional | QR4 |

### Observation
| observation_id | category | revision | weight_percent | evidence_ref | record_type |
|---|---|---|---|---|---|
| O1 | CAT-A | V1 | 60.00 | ER1 | observation |
| O2 | CAT-B | V1 | 40.00 | ER2 | observation |
| O3 | CAT-C | V1 | 0.00 | ER3 | observation |
| — | — | — | — | — | — |

### Expected review
| key | state | expected_bp | observed_bp | evidence_refs |
|---|---|---|---|---|
| CAT-A/V1 | matched_recorded | 6000 | 6000 | QR1, ER1 |
| CAT-B/V1 | matched_recorded | 4000 | 4000 | QR2, ER2 |
| CAT-C/V1 | matched_recorded | 0 | 0 | QR3, ER3 |

6000+4000+0=10000 basis points; signed gap0; optional excluded.
Metrics: known_required_count=3; assessed_count=3; matched_count=3; held_count=0; unidentified_partial_rows=0; optional_count=1; total_basis_points=10000; signed_gap_basis_points=0.

## Related templates
- [[Templates/Baseline Scope and Keys|Baseline Scope and Keys]]
- [[Templates/Independent Observations|Independent Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Gradebook Category Weight Allocation Audit Worksheet|Gradebook Category Weight Allocation Audit Worksheet]]
- [[Home]]
