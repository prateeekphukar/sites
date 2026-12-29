---
kit_id: "software-seat-release-evidence-reconcile-room"
template_type: "release-coverage-review"
status: draft
review_date:
tags:
  - template/software-seat-release-evidence-reconcile-room
---
# Release Coverage Review

> [!info] Compute evidence closure count from unique exact qualifying deassignment records, not actual vendor state.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| Seat/user/plan tuple | Recorded outcome | State | Evidence refs | Needed evidence |
|---|---|---|---|---|
| | | | | |

Known distinct required tuples:   
Recorded deassignment within window:   
Held or missing:   
Unidentified partial rows:   
Evidence coverage % / null:

## Verification gate
- [ ] Coverage=100×recorded exact deassignments/known required distinct tuples incl missing admin. Zero denominator null.
- [ ] Only recorded deassigned, exact approval and evidence, time inclusive start/cutoff and <=as-of.
- [ ] No account access, vendor API/credentials, license purchase, actual removal, employment decisions or compliance claim.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Approved Seat Release Baseline|Approved Seat Release Baseline]]
- [[Templates/Recorded Deassignment Evidence|Recorded Deassignment Evidence]]
- [[Templates/Seat Release Exceptions|Seat Release Exceptions]]
- [[Home]]
