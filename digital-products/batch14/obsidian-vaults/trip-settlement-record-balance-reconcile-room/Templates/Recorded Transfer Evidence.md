---
kit_id: "trip-settlement-record-balance-reconcile-room"
template_type: "recorded-transfer-evidence"
status: draft
review_date:
tags:
  - template/trip-settlement-record-balance-reconcile-room
---
# Recorded Transfer Evidence

> [!info] Record supplied already-recorded transfer metadata; not a payment request.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| Transfer ID | Payer alias | Payee alias | Currency | Amount minor units | Recorded UTC | Evidence ref |
|---|---|---|---|---|---|---|
| | | | | | | |

## Verification gate
- [ ] Positive whole minor units and same currency; explicit distinct known payer/payee.
- [ ] Unique transfer ID/reference; no duplicate/latest preference.
- [ ] Time strictly after opening and at/before cutoff. Unknown or self-transfer held; no actual bank/payment details.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Approved Opening Net Register|Approved Opening Net Register]]
- [[Templates/Transfer Reconciliation Exceptions|Transfer Reconciliation Exceptions]]
- [[Home]]
