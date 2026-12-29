---
kit_id: "consignment-item-custody-state-reconcile-room"
template_type: "consignment-sale-statement-line-coverage-worksheet"
status: draft
review_date:
tags:
  - template/consignment-item-custody-state-reconcile-room
---
# Consignment Sale Statement Line Coverage Worksheet

> [!info] Compare supplied expected consignment sale lines to matching statement records using signed integer minor units.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
### Expected Sales
| sale_id | item | owner | venue | version | period_start | period_end | currency | expected_minor | sale_ref |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

### Statement Lines
| line_id | item | owner | venue | version | period_start | period_end | currency | observed_minor | line_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | |

### Output review
| key | state | expected_minor | observed_minor | difference_minor | evidence_refs |
|---|---|---|---|---|---|
| | | | | | |

## Verification gate
- [ ] 1. Synthetic alias records, no money movement or payout/commission advice, no real identities. Use exact item/owner/venue/version/half-open declared statement start/end/supplied currency logical key. Positive date interval, currency explicit three-letter alias; signed integer minor units including zero, missing invalid. One expected sale per tuple; multiple occurrences need distinct item aliases or scopes, never split automatically.
- [ ] 2. Distinct expected key remains denominator if admin ID missing, partial missing logical key separate, wholly null ignored. Duplicate expected key/ID/ref held; unknown currency/version held.
- [ ] 3. Statement line must have unique line ID/ref, exact full tuple, statement_line type, explicit signed amount; duplicate/reused evidence, stale/wrong scope, mixed currency, missing fields or unknown type held. Extra/unmatched records reported separately without adding denominator; ambiguous partial separately. Known missing expected line retained held/missing; missing not zero.
- [ ] 4. Compare independently sourced minor units, difference=observed−expected; exact match or difference_recorded, held values/difference null except explicit expected value. Report each key separately (no mixed currencies or payout). Assessed includes matches and differences; known denominator includes held, missing. No calculation of commission or actual sale/disposition.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
