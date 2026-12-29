---
kit_id: "sewing-fabric-piece-reservation-check-room"
template_type: "sewing-pattern-piece-cut-count-reconcile-worksheet"
status: draft
review_date:
tags:
  - template/sewing-fabric-piece-reservation-check-room
---
# Sewing Pattern Piece Cut Count Reconcile Worksheet

> [!info] Compare supplied abstract required piece counts with separately recorded cut quantity evidence.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
### Requirements
| requirement_id | pattern | version | view | piece | required_qty | requirement_ref |
|---|---|---|---|---|---|---|
| | | | | | | |

### Cut Observations
| cut_id | pattern | version | view | piece | cut_qty | cut_ref | record_type |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Output review
| key | state | required_qty | observed_qty | remaining_qty | evidence_refs |
|---|---|---|---|---|---|
| | | | | | |

## Verification gate
- [ ] 1. Synthetic abstract pattern/version/view/piece aliases only, no copyrighted pattern text/images or cutting instructions. Positive integer required count; exact key unique across baseline rows; known missing requirement admin ID stays held denominator, absent logical key partial separate, all-null ignored. Duplicate key/admin/ref held.
- [ ] 2. Cut record type cut_observation, unique cut ID/ref, exact pattern/version/view/piece, explicit nonnegative cut count (zero evidenced valid, null missing), no assumed cutting. Duplicate observations/reused IDs/ref, wrong scope, unknown type or missing evidence held; extra/unmatched piece reported separately, not baseline. If extra matches a known pattern/version/view scope without expected piece, add unresolved scope finding; never silently omit.
- [ ] 3. Sum unique compatible counts per known piece. Overage > required holds aggregate (no cap); missing record stays missing and quantities null; explicit zero with evidence yields partial 0 and remaining required. Partial confirmed count less than required, complete equal. Held quantities null, known required explicit preserved.
- [ ] 4. Report distinct known requirement denominator, assessed partial+complete, complete numerator, held/missing and separate unidentified rows. No actual cutting or material suitability claim; do not reconstruct pattern.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
