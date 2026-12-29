---
kit_id: "consignment-item-custody-state-reconcile-room"
template_type: "custody-events"
status: draft
review_date:
tags:
  - template/consignment-item-custody-state-reconcile-room
---
# Custody Events

> [!info] Record independently supplied evidence.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| event_id | item | owner | venue | version | event_utc | event_type | from_state | to_state | evidence_ref |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

## Verification gate
- [ ] Unique event/evidence, exact tuple, chronological UTC before cutoff.
- [ ] Intake awaiting_intake→in_custody; transfer/sold/returned only from in_custody; terminal states stop.
- [ ] Wrong from/to, duplicate timestamp or unknown type holds whole chronology.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Authorities|Authorities]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
