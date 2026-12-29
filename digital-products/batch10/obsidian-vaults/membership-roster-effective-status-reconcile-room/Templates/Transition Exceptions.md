---
kit_id: "membership-roster-effective-status-reconcile-room"
template_type: "transition-exceptions"
status: draft
review_date:
tags:
  - template/membership-roster-effective-status-reconcile-room
---
# Transition Exceptions

> [!info] Review conflicts and invalid transitions against exact state rules.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| Alias | Prior state | Event ID/type | Effective time | Hold reason | Needed evidence |
|---|---|---|---|---|---|
| | | | | | |

## Verification gate
- [ ] Join from not_joined/left → active; active confirmation from active only.
- [ ] Pause from active → paused; resume from paused → active; leave from active/paused → left.
- [ ] Other transitions hold; do not skip an error to reach a later plausible state; future events counted separately.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Status Event History|Status Event History]]
- [[Templates/Cutoff Reconciliation|Cutoff Reconciliation]]
- [[Home]]
