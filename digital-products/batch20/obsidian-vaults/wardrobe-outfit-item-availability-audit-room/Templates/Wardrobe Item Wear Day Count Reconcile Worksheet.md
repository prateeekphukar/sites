---
kit_id: "wardrobe-outfit-item-availability-audit-room"
template_type: "wardrobe-item-wear-day-count-reconcile-worksheet"
status: draft
review_date:
tags:
  - template/wardrobe-outfit-item-availability-audit-room
---
# Wardrobe Item Wear Day Count Reconcile Worksheet

> [!info] Compare synthetic opening and closing wear-day counts with independently recorded distinct dated events.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
### Scopes
| scope_id | item | category | revision | start | end | opening_count | closing_count | inventory_complete | scope_ref |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

### Wear Events
| event_id | item | category | revision | wear_date | evidence_ref | record_type |
|---|---|---|---|---|---|---|
| | | | | | | |

### Results
| key | state | opening_count | closing_count | observed_days | calculated_closing | difference | evidence_refs |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## Verification gate
- [ ] 1. Synthetic item/category/revision and inclusive local date range start<=end, nonnegative whole opening/closing counts. No actual person, brand/photo, clothing recommendations, care or cost-per-wear financial claims. Explicit inventory_complete true required; false/null holds, no event-count guess.
- [ ] 2. Exact item/category/revision/start/end logical key and admin/evidence, overlapping ranges same exact item/category/revision held, duplicate key/ID/ref held. Known key missing admin retained denominator; absent logical alias partial separate, all-null ignored.
- [ ] 3. Each wear event type wear, unique event ID/ref, exact item/category/revision, date inside exactly one range. One distinct wear day per item/day; repeated same-day even distinct IDs held aggregate (do not silently deduplicate). Duplicate/reused evidence, wrong scope, stale/outside date, unknown type, missing fields held; unmatched/partial separate. No inferred events or dates.
- [ ] 4. Only complete exact scope with affirmed inventory and no conflict: observed_days distinct valid local dates; if none and explicitly affirmed inventory complete, zero observed days. calculated_closing=opening+observed_days, difference calculated−reported closing. Held calculations null except explicit opening/closing. Count known scope denominator incl missing admin. No actual wardrobe care, styling or shopping claim.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
