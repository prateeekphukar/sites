---
kit_id: "knitting-section-row-progress-reconcile-room"
template_type: "section-progress-review"
status: draft
review_date:
tags:
  - template/knitting-section-row-progress-reconcile-room
---
# Section Progress Review

> [!info] Compute covered rows from distinct valid inclusive intervals; complement gaps explicitly.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| Section ID | Required rows | Completed rows or null | Gap intervals or unknown | Progress % or null | State | Ref(s) |
|---|---|---|---|---|---|---|
| | | | | | | |

## Verification gate
- [ ] Sum end−start+1 for nonoverlapping ranges only; gaps = required interval minus completed ranges.
- [ ] Explicit zero with reference and no ranges gives progress 0 and whole required gap. Unknown/held metrics null.
- [ ] Complete recorded only if all rows evidenced, no gaps; no pattern reproduction, knitting/fit/needle advice or actual project assurance.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Versioned Section Interval|Versioned Section Interval]]
- [[Templates/Completed Row Range Evidence|Completed Row Range Evidence]]
- [[Templates/Range Exceptions|Range Exceptions]]
- [[Home]]
