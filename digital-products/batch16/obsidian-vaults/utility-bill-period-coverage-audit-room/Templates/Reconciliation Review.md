---
kit_id: "utility-bill-period-coverage-audit-room"
template_type: "reconciliation-review"
status: draft
review_date:
tags:
  - template/utility-bill-period-coverage-audit-room
---
# Reconciliation Review

> [!info] Use supplied evidence only, calculate where explicitly assessable.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| key | state | expected_days | covered_days | gap_days | overlap_days | gaps | overlaps | evidence_refs |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

known_cycle_count:  
assessed_cycle_count:  
held_count:  
unidentified_partial_rows:  

## Verification gate
- [ ] Sweep endpoints; each segment 0 coverage = gap, >=1 covered, >=2 overlap. Count each day once.
- [ ] Covered + gap = expected; adjacency allowed; coverage conflict if overlaps.
- [ ] Held calculations null, no consumption/tariff/payment inference.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Cycles|Cycles]]
- [[Templates/Bill Periods|Bill Periods]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
