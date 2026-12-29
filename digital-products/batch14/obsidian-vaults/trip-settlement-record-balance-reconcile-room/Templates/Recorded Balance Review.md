---
kit_id: "trip-settlement-record-balance-reconcile-room"
template_type: "recorded-balance-review"
status: draft
review_date:
tags:
  - template/trip-settlement-record-balance-reconcile-room
---
# Recorded Balance Review

> [!info] Apply valid supplied records: +amount to payer, −amount to payee.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| Participant alias | Opening signed net | Applied recorded delta | Resulting recorded net | Evidence refs |
|---|---|---|---|---|
| | | | | |

Opening validity:   
Applied records:   
Held records:   
Sum of resulting nets (zero if valid):   
Complete evidence scope / partial verified records:

## Verification gate
- [ ] For each validated transfer add amount to payer, subtract amount from payee. Do not clamp signs or propose payments.
- [ ] Verify sum deltas zero and sum resulting nets zero for valid opening. Held records excluded completely.
- [ ] Partial evidence caveat if any hold; never infer liability or actual completed bank transfer, payment advice, collection or account changes.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Approved Opening Net Register|Approved Opening Net Register]]
- [[Templates/Recorded Transfer Evidence|Recorded Transfer Evidence]]
- [[Templates/Transfer Reconciliation Exceptions|Transfer Reconciliation Exceptions]]
- [[Home]]
