---
kit_id: "archive-register-parts-crosswalk-room"
status: draft
review_date:
---
# Archive Accession Range Disposition Coverage Worksheet

> [!info] Review synthetic bounded accession sequence numbers against explicit interval dispositions.

## Scope (explicit)
- register:
- revision:
- required_start:
- required_end:

### disposition_records
| record_id | register | revision | start | end | state | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Results
| key | number | covering_count | state | disposition | evidence_refs |
|---|---|---|---|---|---|
| | | | | | |

known_number_count:  
exactly_one_count:  
union_covered_count:  
gap_count:  
overlap_count:  
invalid_record_count:  
unidentified_partial_rows:  
complete_scope:  

## Verification gate
- [ ] Use fabricated register ID/revision, required inclusive positive integer range within 1..50, span ≤50. Enumerate every required number explicitly; no actual accessioning, ownership, retention, handling, conservation or legal advice. Expected number denominator = end−start+1 even where observations missing.
- [ ] Each interval must have unique record ID/evidence, exact register/version, record_type interval, explicit issued/reserved/voided, integer start≤end wholly inside declared range and 1..50. Invalid/outside/stale/unknown or duplicate/conflicting IDs/evidence held and excluded from eligible interval coverage; diagnostic count. Partial absent logical interval key separate; blank all null ignored. No clipping or invented allocation.
- [ ] For each required number independently count all eligible inclusive covering intervals. Count 0 gap; 1 covered_recorded with explicit disposition; >1 held_overlap, no preferred state. Union_covered count numbers with >=1 valid coverage (including overlaps); exactly_one, gap, overlap separate. Complete_scope only every required number exactly one with no invalid, duplicate or unidentified observations. Report covered/gap/overlap plus evidence; no actual actions.

## Counterexamples
- 1–3 issued and 3–5 voided: Number3 overlap even though listed records valid; union5, exact4, overlap1. Previous individual key check misses interval intersection.
- 1–2 issued and 4–5 voided: Union4, gap number3, explicit void not gap.
- Outside/unknown/duplicate interval or ID/ref: Exclude and hold diagnostic, do not clip.
- Reserved singleton and blank rows: Explicit reserved covered; wholly blank ignored.

## Links
- [[Templates/Archive Multipart Parent Ordinal Coverage Worksheet|Archive Multipart Parent Ordinal Coverage Worksheet]]
- [[Templates/Archive Finding Aid Folder Version Crosswalk Worksheet|Archive Finding Aid Folder Version Crosswalk Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
