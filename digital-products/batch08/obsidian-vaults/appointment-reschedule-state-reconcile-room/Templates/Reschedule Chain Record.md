---
kit_id: "appointment-reschedule-state-reconcile-room"
template_type: "reschedule-chain-record"
status: draft
review_date:
tags:
  - template/appointment-reschedule-state-reconcile-room
---
# Reschedule Chain Record

> [!info] Record explicit old-to-new linkage, state versions and requested transition.

**Workflow:** 🔗 Old/new reference → 🧾 Version and acceptance → 🕒 Active state count → ⚠ Held conflicts → 📝 Reconciliation draft

## Record
- Chain alias:
- Old appointment ID and version:
- New appointment ID and version:
- Requested transition date/time:
- Approval/confirmation evidence:
- Link evidence source:

## Evidence table
| Event ID | Appointment alias | Version | State as recorded | Evidence |
|---|---|---|---|---|
|  |  |  |  |  |

## Review checklist
- [ ] Verify old/new IDs are distinct.
- [ ] Capture ordered version evidence; do not invent a link.
- [ ] Keep missing or pending confirmation separate.

## Linked templates
- [[Templates/State Evidence|State Evidence]]
- [[Templates/State Conflict Review|State Conflict Review]]
- [[Home]]
