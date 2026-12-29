# Synthetic Example

All records and outcomes fabricated; no actual file, buyer, route or platform claims.

## Digital Edition Logical Item Format Count Reconcile

Scope: edition=ED-A; revision=V1; claimed_logical_count=4; complete_inventory=true

### required_items
| item_admin_id | item | revision | requirement_ref |
|---|---|---|---|
| I1 | ITEM-A | V1 | IR1 |
| I2 | ITEM-B | V1 | IR2 |

### required_item_formats
| requirement_id | item | format_alias | revision | requirement_ref |
|---|---|---|---|---|
| R1 | ITEM-A | PDF | V1 | QR1 |
| R2 | ITEM-A | XLSX | V1 | QR2 |
| R3 | ITEM-B | PDF | V1 | QR3 |
| R4 | ITEM-B | XLSX | V1 | QR4 |

### delivered_files
| file_id | edition | item | format_alias | revision | evidence | record_type |
|---|---|---|---|---|---|---|
| F1 | ED-A | ITEM-A | PDF | V1 | ER1 | file_record |
| F2 | ED-A | ITEM-A | PDF | V1 | ER2 | file_record |
| F3 | ED-A | ITEM-A | XLSX | V1 | ER3 | file_record |
| F4 | ED-A | ITEM-B | PDF | V1 | ER4 | file_record |

### Expected review
| key | state | observed_file_count | evidence_refs |
|---|---|---|---|
| ITEM-A/PDF/V1 | held_duplicate_format | 2 | QR1, ER1, ER2 |
| ITEM-A/XLSX/V1 | exact_once_recorded | 1 | QR2, ER3 |
| ITEM-B/PDF/V1 | exact_once_recorded | 1 | QR3, ER4 |
| ITEM-B/XLSX/V1 | missing_format | 0 | QR4 |

Raw4, declared2, claim4 false, exact-once2 of4, complete logical items0, held duplicate/missing2.
Metrics: declared_item_count=2; claimed_logical_count=4; claimed_count_matches=false; raw_file_count=4; known_required_pair_count=4; exact_once_pair_count=2; fully_complete_item_count=0; held_count=2; unidentified_partial_rows=0; complete_scope=false.

### Counterexamples
- A/PDF twice, A/XLSX, B/PDF vs 2×2: Raw4 but exact-once2, A duplicate, B missing, fully complete0.
- Claim4 with two declared items: Claim mismatch independent of raw file count.
- Claim corrected to2 but matrix incomplete: Still held.
- Duplicate/stale/unknown/partial or missing admin: Known denom retained; no inferring absent format.

## Digital Workbook Blank Demo Role Parity Audit

Scope: release=REL-A; worksheet=SHEET-A; revision=V1

### required_fields
| requirement_id | field | revision | role | expected_token | requirement_ref |
|---|---|---|---|---|---|
| R1 | FIELD-A | V1 | INPUT_SAMPLE | — | QR1 |
| R2 | FIELD-B | V1 | FORMULA | TOKEN-B | QR2 |
| R3 | FIELD-C | V1 | INPUT_SAMPLE | — | QR3 |
| R4 | FIELD-D | V1 | LABEL | TOKEN-D | QR4 |
| — | FIELD-E | V1 | INPUT_EMPTY | — | QR5 |

### blank_records
| record_id | release | worksheet | field | revision | role | presence | token | evidence | record_type |
|---|---|---|---|---|---|---|---|---|---|
| B1 | REL-A | SHEET-A | FIELD-A | V1 | INPUT_SAMPLE | SAMPLE | — | BR1 | blank |
| B2 | REL-A | SHEET-A | FIELD-B | V1 | FORMULA | FORMULA | TOKEN-B | BR2 | blank |
| B3 | REL-A | SHEET-A | FIELD-C | V1 | INPUT_SAMPLE | EMPTY | — | BR3 | blank |
| B4 | REL-A | SHEET-A | FIELD-D | V1 | LABEL | LABEL | TOKEN-D | BR4 | blank |
| B5 | REL-A | SHEET-A | FIELD-E | V1 | INPUT_EMPTY | EMPTY | — | BR5 | blank |

### demo_records
| record_id | release | worksheet | field | revision | role | presence | token | evidence | record_type |
|---|---|---|---|---|---|---|---|---|---|
| D1 | REL-A | SHEET-A | FIELD-A | V1 | INPUT_SAMPLE | SAMPLE | — | DR1 | demo |
| D2 | REL-A | SHEET-A | FIELD-B | V1 | FORMULA | FORMULA | TOKEN-X | DR2 | demo |
| D3 | REL-A | SHEET-A | FIELD-C | V1 | INPUT_SAMPLE | SAMPLE | — | DR3 | demo |
| D4 | REL-A | SHEET-A | FIELD-D | V1 | LABEL | LABEL | TOKEN-D | DR4 | demo |
| D5 | REL-A | SHEET-A | FIELD-E | V1 | INPUT_EMPTY | EMPTY | — | DR5 | demo |

### Expected review
| key | state | blank_presence | demo_presence | evidence_refs |
|---|---|---|---|---|
| FIELD-A/V1 | held_blank_sample_leak | SAMPLE | SAMPLE | QR1, BR1, DR1 |
| FIELD-B/V1 | held_structural_token_mismatch | FORMULA | FORMULA | QR2, BR2, DR2 |
| FIELD-C/V1 | parity_recorded | EMPTY | SAMPLE | QR3, BR3, DR3 |
| FIELD-D/V1 | parity_recorded | LABEL | LABEL | QR4, BR4, DR4 |
| FIELD-E/V1 | held_missing_admin | — | — | QR5, BR5, DR5 |

Five known fields; FIELD-A blank sample leak, B token changed, C valid differing demo, D label parity, E missing admin. Valid role pairs2, held3.
Metrics: known_required_count=5; valid_role_pair_count=2; blank_sample_leak_count=1; structural_mismatch_count=1; held_count=3; unidentified_partial_rows=0.

### Counterexamples
- Same populated count: blank SAMPLE leak and formula token altered: Hold both despite equal count.
- INPUT_SAMPLE EMPTY blank, SAMPLE demo: Valid state difference.
- Fixed/label/formula wrong token or role: Held structural mismatch.
- Known missing admin/partial/blank/unknown: Known required held; partial separate; all-null ignored.

## Related templates
- [[Templates/Digital Edition Logical Item Format Count Reconcile Worksheet|Digital Edition Logical Item Format Count Reconcile Worksheet]]
- [[Templates/Digital Workbook Blank Demo Role Parity Audit Worksheet|Digital Workbook Blank Demo Role Parity Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
