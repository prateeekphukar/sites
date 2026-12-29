---
kit_id: "craft-market-booth-session-assignment-audit-room"
status: draft
review_date:
---
# Craft Market Stock Carryback Reconcile Worksheet

> [!info] Review synthetic event SKU carry-in, restock, disposition and closing carryback counts.

## Review context
- Synthetic scope/revision:
- Source limits:
- Cutoff (if declared):

### Expected
| line_id | sku | revision | opening_count | restock_count | closing_count | complete_log | no_dispositions_affirmed | line_ref |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### Observed
| event_id | sku | revision | disposition | quantity | evidence_ref | record_type |
|---|---|---|---|---|---|---|
| | | | | | | |

### Review
| key | state | opening_count | restock_count | observed_closing | calculated_closing | difference_count | evidence_refs |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

known_required_count:  
assessed_count:  
matched_count:  
held_count:  
unidentified_partial_rows:  

## Verification gate
- [ ] Synthetic event/revision/SKU exact key; explicit nonnegative whole opening brought, restock and observed closing counts. Unique required line admin/ref. Known missing admin held denominator, partial missing logical key separate, all-null ignored; duplicate key/admin/ref held. No actual sales/vendors/customers/payments, price/financial/tax or forecast.
- [ ] Each disposition unique event ID/evidence, exact SKU/revision, type disposition and explicit category sold/donated/damaged/other (non-return); nonnegative whole quantity, zero valid. Duplicate/reused evidence, unknown/stale/mixed scope, missing or negative quantity held. Unmatched/partial separate, no guessed amounts. Complete log affirmed; no events only if no_dispositions_affirmed and complete_log true, contradiction holds.
- [ ] Complete unique evidence only: calculated=opening+restock−sum dispositions, excess disposition holds; difference calculated−observed closing. No cap. Held calculations null; explicit counts retained. No real inventory or sales action.

Unknowns / next evidence:
- 

## Links
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Home]]
