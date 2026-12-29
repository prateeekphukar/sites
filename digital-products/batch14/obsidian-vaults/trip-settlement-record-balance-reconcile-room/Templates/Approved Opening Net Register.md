---
kit_id: "trip-settlement-record-balance-reconcile-room"
template_type: "approved-opening-net-register"
status: draft
review_date:
tags:
  - template/trip-settlement-record-balance-reconcile-room
---
# Approved Opening Net Register

> [!info] Record a distinct approved opening roster as of explicit timestamp, sum zero.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| Participant alias | Currency | Opening net minor units (signed) | Approval ref | Opening UTC |
|---|---|---|---|---|
| | | | | |

## Verification gate
- [ ] One declared currency; never FX or account/financial data.
- [ ] One unique alias and approval reference per opening roster. Signed convention paid minus share.
- [ ] Opening net sum must be zero exactly; invalid/unknown/duplicate roster held, no balancing plug.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Recorded Transfer Evidence|Recorded Transfer Evidence]]
- [[Templates/Recorded Balance Review|Recorded Balance Review]]
- [[Home]]
