---
kit_id: "report-required-partition-coverage-room"
template_type: "coverage-review"
status: draft
review_date:
tags:
  - template/report-required-partition-coverage-room
---
# Coverage Review

> [!info] Count distinct required tuples, not received records; no automatic data/completeness assertion.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
| Metric | Count / value | References / notes |
|---|---:|---|
| Required distinct tuples | | |
| Covered distinct tuples | | |
| Held or missing required | | |
| Unexpected/out-of-period extras | | |
| Coverage % (null if required=0) | | |

## Verification gate
- [ ] Coverage = 100 × covered / distinct required; two decimals for presentation only.
- [ ] An ambiguous key counts once in required scope and never as covered.
- [ ] Review only supplied slices; freshness and contents remain unverified.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Required Slice Inventory|Required Slice Inventory]]
- [[Templates/Received Slice Evidence|Received Slice Evidence]]
- [[Templates/Coverage Exceptions|Coverage Exceptions]]
- [[Home]]
