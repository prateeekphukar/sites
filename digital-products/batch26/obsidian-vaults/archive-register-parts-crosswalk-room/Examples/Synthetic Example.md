# Synthetic Example

All source records/outcomes fabricated; no truth or real state claims.

## Archive Accession Range Disposition Coverage

Scope: register=REG-A; revision=V1; required_start=1; required_end=5

### disposition_records
| record_id | register | revision | start | end | state | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| R1 | REG-A | V1 | 1 | 3 | issued | ER1 | interval |
| R2 | REG-A | V1 | 3 | 5 | voided | ER2 | interval |
| R3 | REG-A | V1 | 6 | 7 | reserved | ER3 | interval |
| — | — | — | — | — | — | — | — |

### Expected review
| key | number | covering_count | state | disposition | evidence_refs |
|---|---|---|---|---|---|
| 1 | 1 | 1 | covered_recorded | issued | ER1 |
| 2 | 2 | 1 | covered_recorded | issued | ER1 |
| 3 | 3 | 2 | held_overlap | — | ER1, ER2 |
| 4 | 4 | 1 | covered_recorded | voided | ER2 |
| 5 | 5 | 1 | covered_recorded | voided | ER2 |

1–3 plus 3–5 gives five covered-number union, one overlap at3, four exactly-one, zero gaps; outside6–7 invalid. Prior interval total length six would overcount.
Metrics: known_number_count=5; exactly_one_count=4; union_covered_count=5; gap_count=0; overlap_count=1; invalid_record_count=1; unidentified_partial_rows=0; complete_scope=false.

### Counterexamples
- 1–3 issued and 3–5 voided: Number3 overlap even though listed records valid; union5, exact4, overlap1. Previous individual key check misses interval intersection.
- 1–2 issued and 4–5 voided: Union4, gap number3, explicit void not gap.
- Outside/unknown/duplicate interval or ID/ref: Exclude and hold diagnostic, do not clip.
- Reserved singleton and blank rows: Explicit reserved covered; wholly blank ignored.

## Archive Multipart Parent Ordinal Coverage

Scope: accession=ACC-A; revision=V1

### expected_parents
| requirement_id | parent | revision | required_part_count | requirement_ref |
|---|---|---|---|---|
| R1 | P-A | V1 | 2 | QR1 |
| R2 | P-B | V1 | 2 | QR2 |
| R3 | P-C | V1 | 1 | QR3 |
| — | P-D | V1 | 1 | QR4 |

### part_observations
| observation_id | accession | parent | revision | ordinal | part_alias | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | ACC-A | P-A | V1 | 1 | PART-A | ER1 | observation |
| O2 | ACC-A | P-A | V1 | 1 | PART-B | ER2 | observation |
| O3 | ACC-A | P-B | V1 | 1 | PART-C | ER3 | observation |
| O4 | ACC-A | P-B | V1 | 2 | PART-D | ER4 | observation |
| O5 | ACC-A | P-C | V1 | 1 | PART-C | ER5 | observation |
| O6 | ACC-A | P-D | V1 | 1 | PART-E | ER6 | observation |
| O7 | ACC-A | — | V1 | 1 | PART-X | ER7 | observation |
| — | — | — | — | — | — | — | — |

### Expected review
| key | state | required_count | missing_ordinals | duplicate_ordinals | conflicting_part_aliases | evidence_refs |
|---|---|---|---|---|---|---|
| P-A/V1 | held_ordinal_conflict | 2 | 2 | 1 |  | QR1, ER1, ER2 |
| P-B/V1 | held_part_alias_conflict | 2 |  |  | PART-C | QR2, ER3, ER4, ER5 |
| P-C/V1 | held_part_alias_conflict | 1 |  |  | PART-C | QR3, ER3, ER5 |
| P-D/V1 | held_missing_admin | 1 |  |  |  | QR4, ER6 |

P-A has two records but ordinal1 twice, missing2; P-B/C share PART-C; P-D admin missing, all four held. Required ordinal count=2+2+1+1=6.
Metrics: known_parent_count=4; required_ordinal_count=6; complete_parent_count=0; held_count=4; unidentified_partial_rows=1; complete_scope=false.

### Counterexamples
- Two observations ordinal1 with required count2: Missing2, duplicate1, held despite correct quantity.
- Same physical part alias across different parent: Both held even ordinals otherwise complete.
- Out-of-range/orphan/unknown/duplicate evidence: Hold diagnostics, don't invent parent.
- Known admin missing and partial/blank: Known denom held, partial separate, blank ignored.

## Archive Finding Aid Folder Version Crosswalk

Scope: collection=COL-A; old_version=V1; new_version=V2

### expected_folders
| requirement_id | folder | old_series | old_box | old_slot | new_series | new_box | new_slot | requirement_ref |
|---|---|---|---|---|---|---|---|---|
| R1 | F-A | SER-A | BOX-A | 1 | SER-A | BOX-B | 1 | QR1 |
| R2 | F-B | SER-A | BOX-A | 2 | SER-A | BOX-B | 2 | QR2 |
| R3 | F-C | SER-B | BOX-C | 1 | SER-B | BOX-C | 1 | QR3 |
| — | F-D | SER-B | BOX-D | 1 | SER-B | BOX-E | 1 | QR4 |

### current_observations
| observation_id | collection | folder | version | series | box | slot | state | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|
| O1 | COL-A | F-A | V2 | SER-A | BOX-B | 1 | moved | ER1 | observation |
| O2 | COL-A | F-B | V2 | SER-A | BOX-B | 2 | moved | ER2 | observation |
| O3 | COL-A | F-C | V2 | SER-B | BOX-C | 1 | unchanged | ER3 | observation |
| O4 | COL-A | F-D | V2 | SER-B | BOX-E | 1 | moved | ER4 | observation |
| O5 | COL-A | — | V2 | SER-B | BOX-E | 2 | moved | ER5 | observation |
| — | — | — | — | — | — | — | — | — | — |

### move_records
| move_id | collection | folder | from_version | from_series | from_box | from_slot | to_version | to_series | to_box | to_slot | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 | COL-A | F-A | V1 | SER-A | BOX-A | 1 | V2 | SER-A | BOX-B | 1 | MR1 | move |
| M2 | COL-A | F-B | V1 | SER-A | BOX-X | 2 | V2 | SER-A | BOX-B | 2 | MR2 | move |
| M3 | COL-A | F-D | V1 | SER-B | BOX-D | 1 | V2 | SER-B | BOX-E | 1 | MR3 | move |

### Expected review
| key | state | new_location | evidence_refs |
|---|---|---|---|
| F-A/V2 | moved_recorded | SER-A/BOX-B/1 | QR1, ER1, MR1 |
| F-B/V2 | held_prior_link | — | QR2, ER2, MR2 |
| F-C/V2 | unchanged_recorded | SER-B/BOX-C/1 | QR3, ER3 |
| F-D/V2 | held_missing_admin | — | QR4, ER4, MR3 |

F-A moved, F-B correct new location but wrong prior box held, F-C unchanged qualifies, F-D missing admin held.
Metrics: known_required_count=4; assessed_count=2; moved_count=1; unchanged_count=1; held_count=2; duplicate_slot_count=0; unidentified_partial_rows=1.

### Counterexamples
- Correct final folder location; move cites incorrect old box: Held prior link, unlike current-location-only rule.
- Unchanged explicit with no move: Qualifies; spurious move held.
- Duplicate new location same collection/version: Hold all affected; different box reuse allowed.
- Missing admin/unknown/partial/blank: Known held, partial separate, blank ignored.

## Related templates
- [[Templates/Archive Accession Range Disposition Coverage Worksheet|Archive Accession Range Disposition Coverage Worksheet]]
- [[Templates/Archive Multipart Parent Ordinal Coverage Worksheet|Archive Multipart Parent Ordinal Coverage Worksheet]]
- [[Templates/Archive Finding Aid Folder Version Crosswalk Worksheet|Archive Finding Aid Folder Version Crosswalk Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
