---
kit_id: "subtitle-cue-interval-conflict-audit-room"
template_type: "cue-interval-inventory"
status: draft
review_date:
tags:
  - template/subtitle-cue-interval-conflict-audit-room
---
# Cue Interval Inventory

> [!info] Record supplied unique cue ID, start/end in integer milliseconds and evidence.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| Cue ID | Track alias | Version | Start ms | End ms | Evidence ref | Valid interval? |
|---|---|---|---|---|---|---|
| | | | | | | |

## Verification gate
- [ ] Half-open interval [start,end) with 0 <= start < end <= explicit media maximum.
- [ ] Repeat cue IDs/evidence hold; wrong track/version, missing, invalid duration/out-of-bounds held.
- [ ] Do not clip, adjust or infer cue timing.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Track Metadata Scope|Track Metadata Scope]]
- [[Templates/Pair Conflict Register|Pair Conflict Register]]
- [[Home]]
