---
kit_id: "digital-edition-logical-item-format-count-reconcile-room"
status: draft
review_date:
---
# Digital Workbook Blank Demo Role Parity Audit Worksheet

> [!info] Review independently supplied blank and demo field metadata under a declared role-specific parity policy.

## Scope (explicit)
- release:
- worksheet:
- revision:

### required_fields
| requirement_id | field | revision | role | expected_token | requirement_ref |
|---|---|---|---|---|---|
| | | | | | |

### blank_records
| record_id | release | worksheet | field | revision | role | presence | token | evidence | record_type |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

### demo_records
| record_id | release | worksheet | field | revision | role | presence | token | evidence | record_type |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

### Results
| key | state | blank_presence | demo_presence | evidence_refs |
|---|---|---|---|---|
| | | | | |

known_required_count:  
valid_role_pair_count:  
blank_sample_leak_count:  
structural_mismatch_count:  
held_count:  
unidentified_partial_rows:  

## Verification gates
- [ ] Synthetic release/worksheet/revision and field IDs plus declared role INPUT_EMPTY,INPUT_SAMPLE,FIXED,LABEL,FORMULA. Unique expected key/admin/ref. FIXED/LABEL/FORMULA require explicit opaque structural token; input roles token null. Known required key missing admin stays held denominator; partial missing logical key separate, blank ignored. No actual cell/formula/text/file/hash reading.
- [ ] Independent blank and demo records, exact key/release/sheet/version/role, unique IDs/ref across sources, correct record_type blank/demo, explicit presence EMPTY/SAMPLE/FIXED/LABEL/FORMULA. Unknown/missing/duplicate/stale/extra/role mismatches held. Input roles require token null; structural roles exact declared token both. No inference from populated count.
- [ ] Parity rule: INPUT_EMPTY blank EMPTY, demo EMPTY or SAMPLE; INPUT_SAMPLE blank EMPTY, demo SAMPLE. Blank SAMPLE hold specific leak. FIXED/LABEL/FORMULA both presence equal role and both tokens exactly declared; token change specific structural mismatch. Any other state held. Legitimate blank EMPTY and demo SAMPLE qualifies despite differing occupancy. Count valid role pairs, leaks, structural mismatch; known denominator retained. No actual workbook inspection or certification.

## Counterexamples
- Same populated count: blank SAMPLE leak and formula token altered: Hold both despite equal count.
- INPUT_SAMPLE EMPTY blank, SAMPLE demo: Valid state difference.
- Fixed/label/formula wrong token or role: Held structural mismatch.
- Known missing admin/partial/blank/unknown: Known required held; partial separate; all-null ignored.

## Links
- [[Templates/Digital Edition Logical Item Format Count Reconcile Worksheet|Digital Edition Logical Item Format Count Reconcile Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
