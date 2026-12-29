# Synthetic Example

All inputs and outcomes fabricated.

## Manuscript Chapter Revision Word Count Reconcile

Scope: project=PROJ-A; revision=V1; inventory_complete=true

### Baseline
| requirement_id | chapter | revision | sequence | planned_count | requirement_ref |
|---|---|---|---|---|---|
| R1 | CH-A | V1 | 1 | 100 | QR1 |
| R2 | CH-B | V1 | 2 | 0 | QR2 |
| — | CH-C | V1 | 3 | 50 | QR3 |

### Observations
| observation_id | chapter | revision | sequence | actual_count | evidence_ref | record_type |
|---|---|---|---|---|---|---|
| O1 | CH-A | V1 | 1 | 120 | ER1 | observation |
| O2 | CH-B | V1 | 2 | 0 | ER2 | observation |
| O3 | CH-C | V1 | 3 | 50 | ER3 | observation |
| O4 | — | V1 | 4 | 20 | ER4 | observation |
| — | — | — | — | — | — | — |

### Expected review
| key | state | planned_count | actual_count | difference_count | evidence_refs |
|---|---|---|---|---|---|
| CH-A/V1 | difference_recorded | 100 | 120 | 20 | QR1, ER1 |
| CH-B/V1 | matched_recorded | 0 | 0 | 0 | QR2, ER2 |
| CH-C/V1 | held_missing_admin | 50 | — | — | QR3, ER3 |

CH-A +20, CH-B explicit zero match, CH-C held, total null.
Metrics: known_required_count=3; assessed_count=2; matched_count=1; held_count=1; unidentified_partial_rows=1; complete_planned_count=undefined; complete_actual_count=undefined; complete_difference_count=undefined.

## Manuscript Cross Reference Target Coverage Audit

Scope: project=PROJ-A; revision=V1

### Baseline
| requirement_id | occurrence | revision | expected_target | target_type | requirement_ref |
|---|---|---|---|---|---|
| R1 | REF-A | V1 | T-A | figure | QR1 |
| R2 | REF-B | V1 | T-A | figure | QR2 |
| R3 | REF-C | V1 | T-B | table | QR3 |
| — | REF-D | V1 | T-C | section | QR4 |

### target_inventory
| target_id | type | revision | inventory_ref |
|---|---|---|---|
| T-A | figure | V1 | IR1 |
| T-B | table | V1 | IR2 |
| T-C | section | V1 | IR3 |

### Observations
| observation_id | occurrence | revision | resolved_target | target_type | target_revision | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | REF-A | V1 | T-A | figure | V1 | ER1 | observation |
| O2 | REF-B | V1 | T-A | figure | V1 | ER2 | observation |
| O3 | REF-C | V1 | T-C | section | V1 | ER3 | observation |
| O4 | REF-D | V1 | T-C | section | V1 | ER4 | observation |
| O5 | — | V1 | T-A | figure | V1 | ER5 | observation |
| — | — | — | — | — | — | — | — |

### Expected review
| key | state | observed_target | evidence_refs |
|---|---|---|---|
| REF-A/V1 | matched_recorded | T-A | QR1, IR1, ER1 |
| REF-B/V1 | matched_recorded | T-A | QR2, IR1, ER2 |
| REF-C/V1 | held_target_mismatch | — | QR3, IR2, IR3, ER3 |
| REF-D/V1 | held_missing_admin | — | QR4, ER4 |

REF-A/B both legitimately target T-A; REF-C mismatch; REF-D missing admin.
Metrics: known_required_count=4; matched_count=2; held_count=2; unidentified_partial_rows=1.

## Related templates
- [[Templates/Baseline Scope and Keys|Baseline Scope and Keys]]
- [[Templates/Independent Observations|Independent Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Manuscript Cross Reference Target Coverage Audit Worksheet|Manuscript Cross Reference Target Coverage Audit Worksheet]]
- [[Home]]
