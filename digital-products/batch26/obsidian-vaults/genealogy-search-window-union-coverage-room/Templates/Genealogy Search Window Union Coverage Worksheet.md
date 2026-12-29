---
kit_id: "genealogy-search-window-union-coverage-room"
status: draft
review_date:
---
# Genealogy Search Window Union Coverage Worksheet

> [!info] Audit explicitly supplied fictional completed search date-year coverage, preserving inaccessible-only gaps.

## Scope (explicit)
- question:
- collection:
- query_variant:
- start_year:
- end_year:

### search_attempts
| attempt_id | question | collection | query_variant | start_year | end_year | outcome | receipt | record_type |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### Results
| key | year | completed_count | inaccessible_count | state | evidence_refs |
|---|---|---|---|---|---|
| | | | | | |

known_year_count:  
covered_year_count:  
gap_year_count:  
inaccessible_only_count:  
no_attempt_count:  
invalid_attempt_count:  
unidentified_partial_rows:  
complete_scope:  

## Verification gate
- [ ] Only fabricated question/collection/query variant and inclusive year window, endpoints whole 1800..2100, span ≤50 (end−start+1). Enumerate every requested year. No real persons/records, actual searching, external access, identity or absence inference.
- [ ] Each independent search attempt unique ID/receipt, type search_attempt, exact question/collection/query variant, integral valid bounded range wholly inside request, explicit FOUND/NO_RESULT/INACCESSIBLE. No converting inaccessible into completed. Duplicate/conflicting IDs/receipts, wrong variant, stale/unknown type/outcome, invalid/outside ranges and missing evidence held diagnostics and excluded, no clipping or guessing. Partial missing logical key separate; wholly null ignored.
- [ ] For each requested year count qualifying completed attempts covering year (FOUND+NO_RESULT); >=1 covered once even overlap. Inaccessible-only if none completed and >=1 valid inaccessible; otherwise no_attempt_covered. Gap = both inaccessible-only and no-attempt, overlap completed counted once in union. Complete scope if zero gaps and zero invalid/unidentified; no historical absence/truth implication from NO_RESULT. Report explicit per-year counts.

## Counterexamples
- 1800–1802 FOUND +1802–1803 NO_RESULT: Four unique covered years, not 5 lengths.
- 1804 INACCESSIBLE: Gap inaccessible-only despite receipt.
- 1805 different query variant: Invalid attempt, no attempt covered.
- Duplicate receipt/outside/unknown/blank: Exclude & flag invalid, blank ignored.

## Links
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
