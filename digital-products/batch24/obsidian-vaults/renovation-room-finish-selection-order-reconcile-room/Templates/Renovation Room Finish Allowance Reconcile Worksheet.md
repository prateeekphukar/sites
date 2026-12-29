---
kit_id: "renovation-room-finish-selection-order-reconcile-room"
status: draft
review_date:
---
# Renovation Room Finish Allowance Reconcile Worksheet

> [!info] Compare synthetic decorative selection allowance amounts with exact independently recorded chosen amounts.

## Review context
- Synthetic scope/revision:
- Source limits:
- Cutoff (if declared):

### Expected
| requirement_id | line | revision | currency | allowance_cents | requirement_ref |
|---|---|---|---|---|---|
| | | | | | |

### Observed
| observation_id | line | revision | currency | chosen_cents | evidence_ref | record_type |
|---|---|---|---|---|---|---|
| | | | | | | |

### Review
| key | state | allowance_cents | chosen_cents | difference_cents | evidence_refs |
|---|---|---|---|---|---|
| | | | | | |

known_required_count:  
assessed_count:  
matched_count:  
held_count:  
unidentified_partial_rows:  
complete_allowance_cents:  
complete_chosen_cents:  
complete_difference_cents:  

## Verification gate
- [ ] Decorative nonstructural synthetic line records only, no real project/contractor data, dimensions, installation, financial/tax/accounting or purchasing advice. One currency alias, integer nonnegative cents, explicit full inventory affirmation. Exact line/revision/currency key, unique admin/ref. Known key missing admin stays required held; partial missing key separate; all-null ignored. Duplicate key/admin/ref held.
- [ ] Independent chosen record type observation exact key/version/currency, unique admin/ref, explicit integer cents incl zero, null missing. Duplicate/reused evidence, wrong revision/currency, unknown type, missing or extra lines held. Never convert currencies or infer an amount.
- [ ] Per assessed line difference chosen−allowance, held chosen/difference null. Complete totals only full unique required set evidenced, affirmation true and no extra/unlinked/held; otherwise aggregate null. No actual payment/order or financial guidance.

Unknowns / next evidence:
- 

## Links
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Home]]
