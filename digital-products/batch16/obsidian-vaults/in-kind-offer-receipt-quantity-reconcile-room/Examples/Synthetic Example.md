---
kit_id: "in-kind-offer-receipt-quantity-reconcile-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Approved Offers

| offer_id | item | unit | version | offered_qty | offer_ref |
|---|---|---|---|---|---|
| O1 | BOOK | copy | V1 | 10 | OFF1 |
| O2 | PEN | piece | V1 | 20 | OFF2 |
| — | BOX | piece | V1 | 4 | OFF3 |

### Receipt Observations

| receipt_id | offer_id | item | unit | version | accepted_qty | received_date | status | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|
| R1 | O1 | BOOK | copy | V1 | 4 | 2027-01-05 | accepted | Q1 | receipt |
| R2 | O1 | BOOK | copy | V1 | 3 | 2027-01-06 | accepted | Q2 | receipt |
| R3 | O2 | PEN | piece | V1 | 21 | 2027-01-06 | accepted | Q3 | receipt |
| R4 | O2 | PEN | piece | V1 | — | 2027-01-06 | pending | Q4 | receipt |
| R5 | — | — | piece | V1 | 2 | 2027-01-06 | accepted | Q5 | receipt |
| — | — | — | — | — | — | — | — | — | — |

### Hand-calculated expected review

BOOK offer 7 of 10 accepted, residual 3 copies. PEN overage held; BOX missing admin held.

| key | state | offered_qty | confirmed_qty | residual_qty | evidence_refs |
|---|---|---|---|---|---|
| BOOK/copy/V1 | partial_recorded | 10 | 7 | 3 | ['OFF1', 'Q1', 'Q2'] |
| PEN/piece/V1 | held_overage | 20 | — | — | ['OFF2', 'Q3', 'Q4'] |
| BOX/piece/V1 | held_missing_admin | 4 | — | — | ['OFF3'] |

Known aggregate counts: held_count=2, unidentified_partial_rows=1, known_offer_count=3, assessed_offer_count=1. Explicit null denotes undefined; not zero. No action or real outcome verification.

## Related templates
- [[Templates/Approved Offers|Approved Offers]]
- [[Templates/Receipt Observations|Receipt Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Home]]
