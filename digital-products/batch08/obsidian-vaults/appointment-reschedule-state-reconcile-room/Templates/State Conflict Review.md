---
kit_id: "appointment-reschedule-state-reconcile-room"
template_type: "reschedule-state-conflict-review"
status: draft
review_date:
tags:
  - template/appointment-reschedule-state-reconcile-room
---
# State Conflict Review

> [!info] Count active recorded IDs and inspect ambiguous transition states.

**Workflow:** 🔗 Old/new reference → 🧾 Version and acceptance → 🕒 Active state count → ⚠ Held conflicts → 📝 Reconciliation draft

## Record
- Chain alias:
- Current explicit active IDs:
- Active count:
- Pending or stale entries:
- Duplicate ID flags:
- Reschedule evidence completeness:

## Evidence table
| Expected | Recorded evidence | Result / hold reason |
|---|---|---|
| Old appointment inactive / replaced |  |  |
| New appointment active |  |  |
| Exactly one active recorded |  |  |
| Confirmation tied to current version |  |  |

## Review checklist
- [ ] Hold when both old/new active or neither active.
- [ ] Hold pending confirmation, conflicts and ambiguous versions.
- [ ] No actual calendar state verification implied.

## Linked templates
- [[Templates/State Evidence|State Evidence]]
- [[Templates/Reschedule Chain Record|Reschedule Chain Record]]
- [[Templates/Reconciliation Draft|Reconciliation Draft]]
- [[Home]]
