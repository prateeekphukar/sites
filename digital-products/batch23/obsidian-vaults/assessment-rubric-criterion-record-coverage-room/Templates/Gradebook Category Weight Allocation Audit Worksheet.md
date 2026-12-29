---
kit_id: "assessment-rubric-criterion-record-coverage-room"
status: draft
review_date:
---
# Gradebook Category Weight Allocation Audit Worksheet

> [!info] Audit invented category weight configuration records using exact basis points, not actual grading.

## Review context
- Synthetic scope/revision:
- Source limits:
- Cutoff (if declared):

### Expected
| requirement_id | category | revision | weight_percent | status | requirement_ref |
|---|---|---|---|---|---|
| | | | | | |

### Observed
| observation_id | category | revision | weight_percent | evidence_ref | record_type |
|---|---|---|---|---|---|
| | | | | | |

### Review
| key | state | expected_bp | observed_bp | evidence_refs |
|---|---|---|---|---|
| | | | | |

known_required_count:  
assessed_count:  
matched_count:  
held_count:  
unidentified_partial_rows:  
optional_count:  
total_basis_points:  
signed_gap_basis_points:  

## Verification gate
- [ ] Only synthetic course config/revision and category aliases, no individual grades/student data/weight recommendations/policy. Exact category/revision key, explicit required or optional, unique requirement admin/ref. Known required key missing admin held; missing logical component partial separate, all-null ignored. Duplicate key/ID/ref or conflicting status held; unknown status unclassified, optional outside denominator.
- [ ] Expected and observed percentage decimal string with up to two fractional digits, 0..100.00; parse exactly to integer basis points (1.25→125), no floating rounding. Explicit zero valid, null missing. Unique observation ID/evidence, exact key/version, type observation. Duplicate/reused evidence, stale, unknown type, wrong/missing amount or expected/observed mismatch held; extra/unlinked separate.
- [ ] Only if all known required uniquely matched with no extra/conflict/partial and required set nonempty, sum integer observed basis points, signed gap=total−10000. Optional excluded, zero explicit included. Otherwise total/gap null. Report difference without grading or policy advice.

Unknowns / next evidence:
- 

## Links
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Home]]
