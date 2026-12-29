---
kit_id: "shared-gear-loan-capacity-check-room"
template_type: "confirmed-loan-ledger"
status: draft
review_date:
tags:
  - template/shared-gear-loan-capacity-check-room
---
# Confirmed Loan Ledger

> [!info] Record unique loan IDs, pool, start, end and quantity with confirmed/tentative/cancelled state.

## Record context
- Anonymous review reference:
- Scope / snapshot time (include timezone):
- Reviewer role:
- Known limitations / unresolved evidence:

## Working table
| Loan ID | Pool ID | Start ISO + offset | End ISO + offset | Qty | State |
|---|---|---|---|---:|---|
| | | | | | |

## Review gate
- [ ] Compute confirmed only; annotate tentative, exclude cancelled.
- [ ] Normalize timezone-qualified timestamps to UTC; start must precede end.
- [ ] Detect duplicate IDs, invalid quantities and unknown pools; hold affected pools.

**Unknowns and next evidence:**
- 

## Linked notes
- [[Templates/Usable Stock Register|Usable Stock Register]]
- [[Templates/Boundary Sweep|Boundary Sweep]]
- [[Home]]
