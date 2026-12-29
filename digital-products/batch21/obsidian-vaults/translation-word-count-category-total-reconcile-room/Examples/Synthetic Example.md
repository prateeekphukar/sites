---
kit_id: "translation-word-count-category-total-reconcile-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Declared context

categories_declared_disjoint_complete=True

### Reports

| report_id | job | document | revision | source_language | target_language | reported_total | report_ref |
|---|---|---|---|---|---|---|---|
| RP1 | JOB-A | DOC-A | V1 | LANG-A | LANG-B | 10 | BR1 |
| RP2 | JOB-B | DOC-B | V1 | LANG-A | LANG-B | 5 | BR2 |

### Expected Categories

| requirement_id | report_id | job | document | revision | source_language | target_language | category | requirement_ref |
|---|---|---|---|---|---|---|---|---|
| R1 | RP1 | JOB-A | DOC-A | V1 | LANG-A | LANG-B | new | QR1 |
| R2 | RP1 | JOB-A | DOC-A | V1 | LANG-A | LANG-B | exact | QR2 |
| R3 | RP1 | JOB-A | DOC-A | V1 | LANG-A | LANG-B | other | QR3 |
| — | RP2 | JOB-B | DOC-B | V1 | LANG-A | LANG-B | new | QR4 |

### Count Observations

| observation_id | report_id | job | document | revision | source_language | target_language | category | count | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|---|
| O1 | RP1 | JOB-A | DOC-A | V1 | LANG-A | LANG-B | new | 7 | ER1 | count |
| O2 | RP1 | JOB-A | DOC-A | V1 | LANG-A | LANG-B | exact | 3 | ER2 | count |
| O3 | RP1 | JOB-A | DOC-A | V1 | LANG-A | LANG-B | other | 0 | ER3 | count |
| O4 | RP2 | JOB-B | DOC-B | V1 | LANG-A | LANG-B | new | 5 | ER4 | count |
| O5 | RP2 | — | DOC-B | V1 | LANG-A | LANG-B | new | 5 | ER5 | count |
| — | — | — | — | — | — | — | — | — | — | — |

### Hand-calculated expected review

RP1 verified three category counts 7+3+0=10 exactly; RP2 known category missing admin held.

| key | state | expected_category_count | verified_category_count | reported_total | calculated_total | difference | evidence_refs |
|---|---|---|---|---|---|---|---|
| RP1/JOB-A/DOC-A/V1/LANG-A/LANG-B | matched_recorded | 3 | 3 | 10 | 10 | 0 | ['BR1', 'ER1', 'ER2', 'ER3'] |
| RP2/JOB-B/DOC-B/V1/LANG-A/LANG-B | held_missing_admin | 1 | 0 | 5 | — | — | ['BR2', 'QR4', 'ER4'] |

needs_user_approval=False, held_count=1, unidentified_partial_rows=1, known_report_count=2, assessed_count=1. Null is not zero.

## Companion workflow: Translation Glossary Required Term Review Coverage

job_alias=JOB-A, source_language=LANG-A, target_language=LANG-B, earliest_review=2027-01-05, cutoff=2027-01-06

### Required Terms
| requirement_id | term | doc_revision | glossary_revision | status | requirement_ref |
|---|---|---|---|---|---|
| R1 | TERM-A | D1 | G1 | required | QR1 |
| R2 | TERM-B | D1 | G1 | required | QR2 |
| — | TERM-C | D1 | G1 | required | QR3 |
| R4 | TERM-D | D1 | G1 | optional | QR4 |

### Reviews
| review_id | term | doc_revision | glossary_revision | outcome | review_date | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | TERM-A | D1 | G1 | approved_match | 2027-01-06 | ER1 | review |
| O2 | TERM-B | D1 | G1 | mismatch | 2027-01-06 | ER2 | review |
| O3 | TERM-C | D1 | G1 | not_reviewed | 2027-01-06 | ER3 | review |
| O4 | — | D1 | G1 | unknown | 2027-01-06 | ER4 | review |
| — | — | — | — | — | — | — | — |

Two of three known required term keys reviewed, one recorded approved and one mismatch; known missing admin held; optional separate.

| key | state | evidence_refs |
|---|---|---|
| TERM-A/D1/G1 | approved_match_recorded | ['QR1', 'ER1'] |
| TERM-B/D1/G1 | mismatch_recorded | ['QR2', 'ER2'] |
| TERM-C/D1/G1 | held_missing_admin | ['QR3', 'ER3'] |

## Related templates
- [[Templates/Baseline and Expected Keys|Baseline and Expected Keys]]
- [[Templates/Independent Observations|Independent Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Translation Glossary Required Term Review Coverage Worksheet|Translation Glossary Required Term Review Coverage Worksheet]]
- [[Home]]
