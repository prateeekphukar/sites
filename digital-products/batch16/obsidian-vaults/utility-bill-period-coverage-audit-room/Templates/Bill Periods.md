---
kit_id: "utility-bill-period-coverage-audit-room"
template_type: "bill-periods"
status: draft
review_date:
tags:
  - template/utility-bill-period-coverage-audit-room
---
# Bill Periods

> [!info] Record independent observation/proposal evidence.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| bill_id | service | unit | version | start | end | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## Verification gate
- [ ] Explicit bill record type; unique bill and evidence IDs, exact service/unit/version.
- [ ] Positive half-open interval wholly within declared cycle; no clipping or invented records.
- [ ] Duplicates, unknown type, wrong scope held; no meter readings or real billing advice.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Cycles|Cycles]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
