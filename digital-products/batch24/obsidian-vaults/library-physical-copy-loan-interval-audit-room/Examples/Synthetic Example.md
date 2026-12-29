# Synthetic Example

All inputs and outcomes fictitious.

## Library Physical Copy Loan Interval Audit

Scope: library=LIB-A; revision=V1; cutoff=2027-01-06

### Baseline
| requirement_id | loan | copy | revision | requirement_ref |
|---|---|---|---|---|
| R1 | LOAN-A | COPY-A | V1 | QR1 |
| R2 | LOAN-B | COPY-A | V1 | QR2 |
| R3 | LOAN-C | COPY-B | V1 | QR3 |
| — | LOAN-D | COPY-C | V1 | QR4 |

### Observation
| observation_id | loan | copy | revision | checkout | actual_return | state | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| O1 | LOAN-A | COPY-A | V1 | 2027-01-01 | 2027-01-04 | returned | ER1 | observation |
| O2 | LOAN-B | COPY-A | V1 | 2027-01-03 | — | active | ER2 | observation |
| O3 | LOAN-C | COPY-B | V1 | 2027-01-06 | — | active | ER3 | observation |
| O4 | LOAN-D | COPY-C | V1 | 2027-01-01 | 2027-01-03 | returned | ER4 | observation |
| O5 | — | COPY-C | V1 | 2027-01-01 | 2027-01-02 | returned | ER5 | observation |
| — | — | — | — | — | — | — | — | — |

### Expected review
| key | state | interval_start | interval_end_exclusive | evidence_refs |
|---|---|---|---|---|
| LOAN-A/COPY-A/V1 | held_overlap | — | — | QR1, ER1, ER2 |
| LOAN-B/COPY-A/V1 | held_overlap | — | — | QR2, ER1, ER2 |
| LOAN-C/COPY-B/V1 | active_recorded | 2027-01-06 | 2027-01-07 | QR3, ER3 |
| LOAN-D/COPY-C/V1 | held_missing_admin | — | — | QR4, ER4 |

COPY-A [Jan1,4) overlaps [Jan3,7); both held. COPY-B active [Jan6,7) valid.
Metrics: known_required_count=4; assessed_count=1; held_count=3; unidentified_partial_rows=1.

## Library Renewal Due Date Chain Audit

Scope: library=LIB-A; copy=COPY-A; loan=LOAN-A; revision=V1; opening_due=2027-01-10; reported_final_due=2027-01-20; complete_chain=true; no_renewals_affirmed=false

### Baseline
| requirement_id | attempt | revision | ordinal | requirement_ref |
|---|---|---|---|---|
| R1 | ATT-A | V1 | 1 | QR1 |
| R2 | ATT-B | V1 | 2 | QR2 |
| R3 | ATT-C | V1 | 3 | QR3 |

### Observation
| observation_id | attempt | revision | ordinal | state | prior_due | new_due | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| O1 | ATT-A | V1 | 1 | approved | 2027-01-10 | 2027-01-20 | ER1 | observation |
| O2 | ATT-B | V1 | 2 | denied | 2027-01-20 | — | ER2 | observation |
| O3 | ATT-C | V1 | 3 | pending | 2027-01-20 | — | ER3 | observation |
| — | — | — | — | — | — | — | — | — |

### Expected review
| key | state | effective_due | evidence_refs |
|---|---|---|---|
| ATT-A/V1 | approved_recorded | 2027-01-20 | QR1, ER1 |
| ATT-B/V1 | denied_recorded | 2027-01-20 | QR2, ER2 |
| ATT-C/V1 | pending_recorded | 2027-01-20 | QR3, ER3 |

Jan10→Jan20 approved; denied/pending keep Jan20; final matches.
Metrics: known_required_count=3; assessed_count=3; held_count=0; unidentified_partial_rows=0; calculated_final_due=2027-01-20; final_matches=true.

## Related templates
- [[Templates/Baseline Scope and Keys|Baseline Scope and Keys]]
- [[Templates/Independent Observations|Independent Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Library Renewal Due Date Chain Audit Worksheet|Library Renewal Due Date Chain Audit Worksheet]]
- [[Home]]
