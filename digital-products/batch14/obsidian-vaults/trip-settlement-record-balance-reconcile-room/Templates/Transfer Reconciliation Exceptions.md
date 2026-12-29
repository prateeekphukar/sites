---
kit_id: "trip-settlement-record-balance-reconcile-room"
template_type: "transfer-reconciliation-exceptions"
status: draft
review_date:
tags:
  - template/trip-settlement-record-balance-reconcile-room
---
# Transfer Reconciliation Exceptions

> [!info] Preserve invalid opening or held transfer rows with evidence references.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| Transfer ID / opening | Hold reason | Refs | Needed evidence | Review state |
|---|---|---|---|---|
| | | | | |

## Verification gate
- [ ] Nonzero or invalid opening blocks all calculations (resulting sum null).
- [ ] Duplicate, unknown payer/payee, self, currency, amount, chronology and missing evidence hold whole record.
- [ ] No suggestion who pays whom; no automatic transfer or collection.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Approved Opening Net Register|Approved Opening Net Register]]
- [[Templates/Recorded Transfer Evidence|Recorded Transfer Evidence]]
- [[Templates/Recorded Balance Review|Recorded Balance Review]]
- [[Home]]
