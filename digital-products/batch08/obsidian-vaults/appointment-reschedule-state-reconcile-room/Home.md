---
kit_id: "appointment-reschedule-state-reconcile-room"
type: vault-index
status: draft
---
# Appointment Reschedule State Reconciliation Room

Reconcile old/new appointment IDs and versions from supplied reschedule evidence. Detect stale, duplicate, pending and double-active states without modifying schedules.

**Workflow:** 🔗 Old/new reference → 🧾 Version and acceptance → 🕒 Active state count → ⚠ Held conflicts → 📝 Reconciliation draft

## Reusable notes
- [[Templates/Reschedule Chain Record|Reschedule Chain Record]]
- [[Templates/State Evidence|State Evidence]]
- [[Templates/State Conflict Review|State Conflict Review]]
- [[Templates/Reconciliation Draft|Reconciliation Draft]]

## Example and working folder
- [[Examples/Synthetic Example|Synthetic Example]]
- [[Records/Records README|Working records]]

Open the individual kit folder as its own Obsidian vault. Duplicate needed templates into Records, give them unique names and update links. Replace blank fields only with authorized, minimized aliases/evidence references. Explicitly record unknowns; never infer live calendar state or send/modify anything from these notes.
