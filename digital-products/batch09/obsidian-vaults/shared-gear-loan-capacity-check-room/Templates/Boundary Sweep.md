---
kit_id: "shared-gear-loan-capacity-check-room"
template_type: "boundary-sweep"
status: draft
review_date:
tags:
  - template/shared-gear-loan-capacity-check-room
---
# Boundary Sweep

> [!info] Compute exact quantity at each boundary with half-open intervals.

## Record context
- Anonymous review reference:
- Scope / snapshot time (include timezone):
- Reviewer role:
- Known limitations / unresolved evidence:

## Working table
| Pool ID | UTC boundary | End qty | Start qty | Active qty to next boundary |
|---|---|---:|---:|---:|
| | | | | |

## Review gate
- [ ] Sort each pool by distinct boundary instant; subtract all ending quantities first, then add starts.
- [ ] Record running active quantities to the next boundary; peak=max active; ties earliest.
- [ ] Zero confirmed loans = 0 peak; held pool peak unknown.

**Unknowns and next evidence:**
- 

## Linked notes
- [[Templates/Usable Stock Register|Usable Stock Register]]
- [[Templates/Confirmed Loan Ledger|Confirmed Loan Ledger]]
- [[Home]]
