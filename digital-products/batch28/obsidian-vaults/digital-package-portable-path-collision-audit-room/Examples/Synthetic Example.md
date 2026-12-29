# Synthetic Example

All records and outcomes fabricated; no actual file, buyer, route or platform claims.

## Digital Package Portable Path Collision Audit

Scope: release=REL-A; revision=V1; inventory_complete=true

### file_records
| file_id | release | revision | relative_path | evidence | record_type |
|---|---|---|---|---|---|
| F1 | REL-A | V1 | Docs/Guide.pdf | ER1 | file_record |
| F2 | REL-A | V1 | docs/guide.pdf | ER2 | file_record |
| F3 | REL-A | V1 | README | ER3 | file_record |
| F4 | REL-A | V1 | README/Guide | ER4 | file_record |
| F5 | REL-A | V1 | CON.txt | ER5 | file_record |
| F6 | REL-A | V1 | Assets/Icon.png | ER6 | file_record |
| F7 | REL-A | V1 | README2/Guide.pdf | ER7 | file_record |
| — | — | — | — | — | — |

### Expected review
| key | state | canonical_destination | conflicting_ids | evidence_refs |
|---|---|---|---|---|
| F1 | held_case_collision | docs/guide.pdf | F2 | ER1, ER2 |
| F2 | held_case_collision | docs/guide.pdf | F1 | ER2, ER1 |
| F3 | held_prefix_collision | readme | F4 | ER3, ER4 |
| F4 | held_prefix_collision | readme/guide | F3 | ER4, ER3 |
| F5 | held_invalid_path | — |  | ER5 |
| F6 | clear_recorded | assets/icon.png |  | ER6 |
| F7 | clear_recorded | readme2/guide.pdf |  | ER7 |

Valid paths6, canonical destinations5, equality pair2 and whole-component prefix pair2 held, CON.txt invalid, 2 clear including README2/Guide.pdf (not a prefix collision).
Metrics: known_record_count=7; valid_path_count=6; canonical_destination_count=5; clear_count=2; collision_count=4; invalid_record_count=1; unidentified_partial_rows=0; complete_scope=false.

### Counterexamples
- Docs/Guide.pdf and docs/guide.pdf: Distinct originals, canonical duplicate, both held.
- README and README/Guide: Whole-component file prefix conflict both held; README2 not prefix.
- CON.txt, empty, dotdot, unsupported separator: Invalid profile held; no normalization to qualify.
- Incomplete list, missing admin/partial/blank: Incomplete scope held; partial separate, blank ignored.

## Digital Package Measured Attachment Byte Budget

Scope: release=REL-A; edition=ED-A; revision=V1; max_count=2; max_per_attachment_bytes=10; total_byte_limit=20; complete_inventory=true

### required_slots
| requirement_id | slot | revision | raw_estimated_bytes | requirement_ref |
|---|---|---|---|---|
| R1 | SLOT-A | V1 | 15 | QR1 |
| R2 | SLOT-B | V1 | 6 | QR2 |

### measured_attachments
| measurement_id | slot | revision | release | edition | packed_bytes | evidence | record_type |
|---|---|---|---|---|---|---|---|
| M1 | SLOT-A | V1 | REL-A | ED-A | 12 | ER1 | measurement |
| M2 | SLOT-B | V1 | REL-A | ED-A | 6 | ER2 | measurement |

### Expected review
| key | state | raw_estimated_bytes | packed_bytes | delta_bytes | slot_headroom_bytes | evidence_refs |
|---|---|---|---|---|---|---|
| SLOT-A/V1 | per_slot_limit_exceeded | 15 | 12 | -3 | -2 | QR1, ER1 |
| SLOT-B/V1 | slot_within_recorded_limit | 6 | 6 | 0 | 4 | QR2, ER2 |

Measured12+6=18 total within20; slot A headroom −2, raw delta −3; count2 within2; per-slot false.
Metrics: known_required_count=2; measured_count=2; raw_total_bytes=21; packed_total_bytes=18; total_headroom_bytes=2; count_gate=true; total_gate=true; per_slot_gate=false; complete_scope=false; held_count=1; unidentified_partial_rows=0.

### Counterexamples
- Packed 12+6, per-slot10, total20: Total18 within but slot A exceeds by2; not ready.
- Raw15 packed12: Measured delta−3, not compression prediction.
- Explicit zero vs absent measured bytes: Zero valid, missing held.
- Duplicate/stale/extra or missing admin/partial: Hold denominator; incomplete aggregate null.

## Related templates
- [[Templates/Digital Package Portable Path Collision Audit Worksheet|Digital Package Portable Path Collision Audit Worksheet]]
- [[Templates/Digital Package Measured Attachment Byte Budget Worksheet|Digital Package Measured Attachment Byte Budget Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
