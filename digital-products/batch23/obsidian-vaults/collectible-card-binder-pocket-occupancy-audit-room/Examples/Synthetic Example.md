# Synthetic Example

All inputs and records fictitious.

## Collectible Card Binder Pocket Occupancy Audit

Scope: collection=COL-A; binder=BINDER-A; revision=V1; page_count=2; pockets_per_page=3

### Baseline
| requirement_id | page | pocket | copy | revision | requirement_ref |
|---|---|---|---|---|---|
| R1 | 1 | 1 | COPY-A | V1 | QR1 |
| R2 | 1 | 2 | COPY-B | V1 | QR2 |
| — | 2 | 1 | COPY-C | V1 | QR3 |

### Observation
| observation_id | page | pocket | copy | revision | state | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | 1 | 1 | COPY-A | V1 | occupied | ER1 | observation |
| O2 | 1 | 2 | — | V1 | empty | ER2 | observation |
| O3 | 2 | 1 | COPY-C | V1 | occupied | ER3 | observation |
| O4 | — | 2 | — | V1 | empty | ER4 | observation |
| — | — | — | — | — | — | — | — |

### Expected review
| key | state | observed_copy | evidence_refs |
|---|---|---|---|
| 1/1/V1 | matched_recorded | COPY-A | QR1, ER1 |
| 1/2/V1 | empty_recorded | — | QR2, ER2 |
| 2/1/V1 | held_missing_admin | — | QR3, ER3 |

Known 3 coordinates, matched1, explicit empty1, held1.
Metrics: known_required_count=3; assessed_count=2; matched_count=1; held_count=1; unidentified_partial_rows=1.

## Collectible Card Set Variant Copy Coverage

Scope: set=SET-A; revision=V1; inventory_complete=true

### Baseline
| requirement_id | base_card | variant | revision | target_count | status | requirement_ref |
|---|---|---|---|---|---|---|
| R1 | CARD-A | PLAIN | V1 | 2 | required | QR1 |
| R2 | CARD-A | VAR-A | V1 | 1 | required | QR2 |
| — | CARD-B | VAR-B | V1 | 1 | required | QR3 |
| R4 | CARD-C | PLAIN | V1 | 1 | optional | QR4 |

### Observation
| observation_id | base_card | variant | revision | copy | ownership | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | CARD-A | PLAIN | V1 | CP-A | owned | ER1 | observation |
| O2 | CARD-A | PLAIN | V1 | CP-B | owned | ER2 | observation |
| O3 | CARD-B | VAR-B | V1 | CP-C | owned | ER3 | observation |
| O4 | — | VAR-B | V1 | CP-D | owned | ER4 | observation |
| — | — | — | — | — | — | — | — |

### Expected review
| key | state | target_count | owned_count | difference_count | evidence_refs |
|---|---|---|---|---|---|
| CARD-A/PLAIN/V1 | matched_recorded | 2 | 2 | 0 | QR1, ER1, ER2 |
| CARD-A/VAR-A/V1 | zero_owned_affirmed | 1 | 0 | -1 | QR2 |
| CARD-B/VAR-B/V1 | held_missing_admin | 1 | — | — | QR3, ER3 |

PLAIN count 2 of 2, VAR-A explicit zero of target1, missing admin held.
Metrics: known_required_count=3; assessed_count=2; matched_count=1; held_count=1; unidentified_partial_rows=1; optional_count=1.

## Related templates
- [[Templates/Baseline Scope and Keys|Baseline Scope and Keys]]
- [[Templates/Independent Observations|Independent Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Collectible Card Set Variant Copy Coverage Worksheet|Collectible Card Set Variant Copy Coverage Worksheet]]
- [[Home]]
