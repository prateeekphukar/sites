---
kit_id: "membership-roster-effective-status-reconcile-room"
template_type: "cutoff-reconciliation"
status: draft
review_date:
tags:
  - template/membership-roster-effective-status-reconcile-room
---
# Cutoff Reconciliation

> [!info] Compare derived status at cutoff against supplied roster records.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| Alias | Roster state | Derived state | Result | Future count | Evidence refs |
|---|---|---|---|---|---|
| | | | | | |

Assessed distinct aliases:   
Matching:   
Held:

## Verification gate
- [ ] One result per distinct alias across snapshot and events; held status derived null.
- [ ] Distinguish mismatch, missing roster, duplicate/invalid and unknown.
- [ ] Never infer membership from a payment, attendance or eligibility rule; no account changes.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Roster Snapshot|Roster Snapshot]]
- [[Templates/Status Event History|Status Event History]]
- [[Templates/Transition Exceptions|Transition Exceptions]]
- [[Home]]
