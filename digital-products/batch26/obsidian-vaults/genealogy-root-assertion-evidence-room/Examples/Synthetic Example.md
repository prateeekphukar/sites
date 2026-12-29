# Synthetic Example

All source records/outcomes fabricated; no truth or real state claims.

## Genealogy Source Root Lineage Audit

Scope: question=QUESTION-A; minimum_distinct_roots=2

### root_inventory
| root_admin_id | root | locator | evidence_ref |
|---|---|---|---|
| R1 | ROOT-A | LOC-A | RR1 |
| R2 | ROOT-B | LOC-B | RR2 |
| — | ROOT-C | LOC-C | RR3 |

### citation_records
| citation_id | question | root | kind | locator | lineage_evidence | citation_evidence | record_type |
|---|---|---|---|---|---|---|---|
| C1 | QUESTION-A | ROOT-A | DERIVATIVE | DER-1 | LR1 | ER1 | citation |
| C2 | QUESTION-A | ROOT-A | DERIVATIVE | DER-2 | LR2 | ER2 | citation |
| C3 | QUESTION-A | ROOT-C | ROOT | LOC-C | — | ER3 | citation |
| C4 | QUESTION-A | — | DERIVATIVE | DER-4 | LR4 | ER4 | citation |
| — | — | — | — | — | — | — | — |

### Expected review
| key | state | qualifying_citation_count | evidence_refs |
|---|---|---|---|
| ROOT-A | covered_root_recorded | 2 | RR1, LR1, ER1, LR2, ER2 |
| ROOT-B | missing_citation | 0 | RR2 |
| ROOT-C | held_missing_admin | 0 | RR3, ER3 |

Two documented derivative citations both ROOT-A; qualifying citations2 but distinct roots1; target2 shortfall1, ROOT-C missing admin held.
Metrics: known_root_count=3; qualifying_citation_count=2; distinct_covered_root_count=1; minimum_distinct_roots=2; shortfall=1; held_root_count=1; unidentified_partial_rows=1; minimum_met=false.

### Counterexamples
- Two derivative citations same root, minimum2: Distinct count1, shortfall1; cite count two cannot satisfy minimum.
- Add valid ROOT citation for distinct root B: Distinct count2; citation count3; only if unresolved scope cleared can minimum_met true.
- ROOT wrong locator, DERIVATIVE missing lineage evidence, orphan: Hold, no inferred independence.
- Known missing admin/partial/blank: Known held, partial separate, blank ignored.

## Genealogy Assertion Variant Review Evidence

Scope: question=QUESTION-A; field_alias=FIELD-A

### required_assertions
| requirement_id | assertion | value_alias | source_root | source_locator | requirement_ref |
|---|---|---|---|---|---|
| R1 | AS-A | VALUE-A | ROOT-A | LOC-A | QR1 |
| R2 | AS-B | VALUE-A | ROOT-B | LOC-B | QR2 |
| R3 | AS-C | VALUE-B | ROOT-C | LOC-C | QR3 |
| R4 | AS-D | VALUE-B | ROOT-D | LOC-D | QR4 |
| — | AS-E | VALUE-A | ROOT-E | LOC-E | QR5 |

### review_observations
| review_id | question | field_alias | assertion | value_alias | source_root | source_locator | state | final_evidence | record_type |
|---|---|---|---|---|---|---|---|---|---|
| O1 | QUESTION-A | FIELD-A | AS-A | VALUE-A | ROOT-A | LOC-A | REVIEWED | ER1 | review |
| O2 | QUESTION-A | FIELD-A | AS-B | VALUE-A | ROOT-B | LOC-B | REVIEWED | ER2 | review |
| O3 | QUESTION-A | FIELD-A | AS-C | VALUE-B | ROOT-C | LOC-C | REVIEWED | ER3 | review |
| O4 | QUESTION-A | FIELD-A | AS-D | VALUE-B | ROOT-D | LOC-X | REVIEWED | ER4 | review |
| O5 | QUESTION-A | FIELD-A | AS-E | VALUE-A | ROOT-E | LOC-E | OPEN | — | review |
| O6 | QUESTION-A | FIELD-A | — | VALUE-A | ROOT-E | LOC-E | OPEN | — | review |
| — | — | — | — | — | — | — | — | — | — |

### Expected review
| key | state | value_alias | source_root | source_locator | evidence_refs |
|---|---|---|---|---|---|
| AS-A | reviewed_recorded | VALUE-A | ROOT-A | LOC-A | QR1, ER1 |
| AS-B | reviewed_recorded | VALUE-A | ROOT-B | LOC-B | QR2, ER2 |
| AS-C | reviewed_recorded | VALUE-B | ROOT-C | LOC-C | QR3, ER3 |
| AS-D | held_source_mismatch | VALUE-B | ROOT-D | LOC-D | QR4, ER4 |
| AS-E | held_missing_admin | VALUE-A | ROOT-E | LOC-E | QR5 |

Three reviewed records A,A,B yield two variants and conflict, even all three reviewed. Wrong locator AS-D held; AS-E admin missing held.
Metrics: known_required_count=5; reviewed_count=3; open_count=0; held_count=2; distinct_observed_value_count=2; conflict_present=true; unidentified_partial_rows=1.

### Counterexamples
- Three valid reviews values A,A,B: Distinct2 conflict remains, not resolved by review.
- Wrong locator but matching value/source root: Held source mismatch; exact root alone insufficient.
- OPEN explicit no final evidence vs absent: OPEN assessed separately, missing held.
- Duplicate/unknown/missing admin/partial/blank: Known held, partial separate, blank ignored.

## Related templates
- [[Templates/Genealogy Source Root Lineage Audit Worksheet|Genealogy Source Root Lineage Audit Worksheet]]
- [[Templates/Genealogy Assertion Variant Review Evidence Worksheet|Genealogy Assertion Variant Review Evidence Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
