---
kit_id: "move-box-arrival-manifest-reconcile-room"
template_type: "exception-register"
status: draft
review_date:
tags:
  - template/move-box-arrival-manifest-reconcile-room
---
# Exception Register

> [!info] Join dispatch/arrival by unique ID, compare expected and observed room after validating references.

## Record context
- Anonymous review reference:
- Scope / snapshot time (include timezone):
- Reviewer role:
- Known limitations / unresolved evidence:

## Working table
| Box ID | Dispatch ref | Arrival ref | Expected room | Observed room | State | Next evidence needed |
|---|---|---|---|---|---|---|
| | | | | | | |

## Review gate
- [ ] Duplicate ID on either side holds all rows for the ID.
- [ ] Mark unique dispatched-only missing arrival, received-only unexpected arrival, missing evidence held, different room wrong-room.
- [ ] Mark matched only after references and room agree; never call missing physical loss.

**Unknowns and next evidence:**
- 

## Linked notes
- [[Templates/Dispatch Manifest|Dispatch Manifest]]
- [[Templates/Arrival Evidence|Arrival Evidence]]
- [[Home]]
