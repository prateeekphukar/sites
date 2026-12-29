# Synthetic Example

All source records/outcomes fabricated; no truth or real state claims.

## Genealogy Search Window Union Coverage

Scope: question=QUESTION-A; collection=COL-A; query_variant=QUERY-A; start_year=1800; end_year=1805

### search_attempts
| attempt_id | question | collection | query_variant | start_year | end_year | outcome | receipt | record_type |
|---|---|---|---|---|---|---|---|---|
| A1 | QUESTION-A | COL-A | QUERY-A | 1800 | 1802 | FOUND | ER1 | search_attempt |
| A2 | QUESTION-A | COL-A | QUERY-A | 1802 | 1803 | NO_RESULT | ER2 | search_attempt |
| A3 | QUESTION-A | COL-A | QUERY-A | 1804 | 1804 | INACCESSIBLE | ER3 | search_attempt |
| A4 | QUESTION-A | COL-A | QUERY-B | 1805 | 1805 | FOUND | ER4 | search_attempt |
| — | — | — | — | — | — | — | — | — |

### Expected review
| key | year | completed_count | inaccessible_count | state | evidence_refs |
|---|---|---|---|---|---|
| 1800 | 1800 | 1 | 0 | covered_recorded | ER1 |
| 1801 | 1801 | 1 | 0 | covered_recorded | ER1 |
| 1802 | 1802 | 2 | 0 | covered_recorded | ER1, ER2 |
| 1803 | 1803 | 1 | 0 | covered_recorded | ER2 |
| 1804 | 1804 | 0 | 1 | inaccessible_only | ER3 |
| 1805 | 1805 | 0 | 0 | no_attempt_covered |  |

1800–03 four covered, 1802 overlap counts once; 1804 inaccessible-only; 1805 wrong variant rejected/no attempt. 6 requested, 4 covered, 2 gaps.
Metrics: known_year_count=6; covered_year_count=4; gap_year_count=2; inaccessible_only_count=1; no_attempt_count=1; invalid_attempt_count=1; unidentified_partial_rows=0; complete_scope=false.

### Counterexamples
- 1800–1802 FOUND +1802–1803 NO_RESULT: Four unique covered years, not 5 lengths.
- 1804 INACCESSIBLE: Gap inaccessible-only despite receipt.
- 1805 different query variant: Invalid attempt, no attempt covered.
- Duplicate receipt/outside/unknown/blank: Exclude & flag invalid, blank ignored.

## Related templates
- [[Templates/Genealogy Search Window Union Coverage Worksheet|Genealogy Search Window Union Coverage Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
