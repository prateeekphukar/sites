---
kit_id: "subtitle-cue-interval-conflict-audit-room"
template_type: "pair-conflict-register"
status: draft
review_date:
tags:
  - template/subtitle-cue-interval-conflict-audit-room
---
# Pair Conflict Register

> [!info] Compare ALL distinct unordered valid cue pairs including nesting, not adjacent rows only.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| Cue A | Cue B | max(start A,B) | min(end A,B) | Conflict? | Source refs |
|---|---|---|---|---|---|
| | | | | | |

## Verification gate
- [ ] Pairs overlap if max(starts) < min(ends), strict inequality.
- [ ] Adjacent end=start valid, no overlap; nested cues can overlap multiple other cues.
- [ ] Count each unordered pair once; list each affected ID and all counterpart IDs separately. Held cues not assessed.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Cue Interval Inventory|Cue Interval Inventory]]
- [[Templates/Interval Audit Review|Interval Audit Review]]
- [[Home]]
