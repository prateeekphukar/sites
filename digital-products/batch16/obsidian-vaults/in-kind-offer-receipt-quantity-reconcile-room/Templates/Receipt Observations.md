---
kit_id: "in-kind-offer-receipt-quantity-reconcile-room"
template_type: "receipt-observations"
status: draft
review_date:
tags:
  - template/in-kind-offer-receipt-quantity-reconcile-room
---
# Receipt Observations

> [!info] Record independent observation/proposal evidence.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| receipt_id | offer_id | item | unit | version | accepted_qty | received_date | status | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

## Verification gate
- [ ] Unique accepted receipt ID/evidence, exact offer/item/unit/version and date <= cutoff.
- [ ] Positive integer count, pending/unknown held; duplicate or incorrect evidence holds.
- [ ] Sum qualifying receipts only; overage held, never cap.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Approved Offers|Approved Offers]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
