---
kit_id: "garden-harvest-container-net-weight-reconcile-room"
template_type: "garden-harvest-disposition-quantity-reconcile-worksheet"
status: draft
review_date:
tags:
  - template/garden-harvest-container-net-weight-reconcile-room
---
# Garden Harvest Disposition Quantity Reconcile Worksheet

> [!info] Compare synthetic declared harvest amount with explicit same-unit disposition evidence.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
### Batches
| batch_id | batch | crop | revision | unit | declared_total | completeness | batch_ref |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Allocations
| allocation_id | batch | crop | revision | unit | disposition | quantity | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### Results
| key | state | declared_total | allocated_total | remaining | evidence_refs |
|---|---|---|---|---|---|
| | | | | | |

## Verification gate
- [ ] 1. Synthetic harvest batch/crop/revision/unit exact key; count or kg/g/lb, nonnegative finite quantity and count must whole. Explicit completeness affirmation required, no inference. No agronomy, food safety, preservation, personal recipients or actual harvest action.
- [ ] 2. Unique batch/admin/ref; known missing admin stays held denominator, missing logical component partial separate, wholly null ignored. Duplicate batch key/admin/ref holds.
- [ ] 3. Distinct allocation ID and unique evidence, type allocation, exact batch/crop/revision/unit. Explicit disposition retained/shared/recorded_loss/other; nonnegative amount, count whole. Zero valid; null missing. Unknown status/type, conflicting/reused/duplicate IDs/ref, wrong unit/revision, missing evidence held. Same disposition may have multiple distinct allocation records, not repeated ID. Extra/unlinked separately, no invented amounts.
- [ ] 4. Only affirmed complete batch with all qualifying unique evidence: sum allocations, remaining=declared−allocated. Over-allocation holds aggregate, no cap. No events qualifies zero only if declared total zero and completeness true; if positive with no evidence held incomplete. Sum=total balanced, lower partial recorded unexplained residual; held sum/residual null. Never pool units or claim food disposition in fact.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
