---
kit_id: "wardrobe-outfit-item-availability-audit-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Declared context

plan_date=2027-01-06, earliest_observed=2027-01-05

### Expected Items

| requirement_id | outfit | item | revision | category | required_status | requirement_ref |
|---|---|---|---|---|---|---|
| R1 | OUT-A | ITEM-A | V1 | CAT-A | required | QR1 |
| R2 | OUT-A | ITEM-B | V1 | CAT-A | required | QR2 |
| — | OUT-A | ITEM-C | V1 | CAT-B | required | QR3 |
| R4 | OUT-A | ITEM-D | V1 | CAT-B | optional | QR4 |

### Item Observations

| observation_id | outfit | item | revision | state | observed_date | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | OUT-A | ITEM-A | V1 | available | 2027-01-06 | ER1 | observation |
| O2 | OUT-A | ITEM-B | V1 | laundry | 2027-01-06 | ER2 | observation |
| O3 | OUT-A | ITEM-C | V1 | available | 2027-01-06 | ER3 | observation |
| O4 | OUT-A | — | V1 | unknown | 2027-01-06 | ER4 | observation |
| — | — | — | — | — | — | — | — |

### Hand-calculated expected review

Two of three known required items assessed; one available, one laundry; known missing admin held, optional separate.

| key | state | recorded_availability | evidence_refs |
|---|---|---|---|
| OUT-A/ITEM-A/V1 | available_recorded | available | ['QR1', 'ER1'] |
| OUT-A/ITEM-B/V1 | not_available_recorded | laundry | ['QR2', 'ER2'] |
| OUT-A/ITEM-C/V1 | held_missing_admin | — | ['QR3', 'ER3'] |

needs_user_approval=False, held_count=1, unidentified_partial_rows=1, known_required_count=3, assessed_count=2, available_count=1, optional_count=1. Null is not zero.

## Companion workflow: Wardrobe Item Wear Day Count Reconcile



### Scopes
| scope_id | item | category | revision | start | end | opening_count | closing_count | inventory_complete | scope_ref |
|---|---|---|---|---|---|---|---|---|---|
| S1 | ITEM-A | CAT-A | V1 | 2027-01-01 | 2027-01-06 | 10 | 12 | True | SR1 |
| S2 | ITEM-B | CAT-B | V1 | 2027-01-01 | 2027-01-06 | 0 | 0 | True | SR2 |
| — | ITEM-C | CAT-C | V1 | 2027-01-01 | 2027-01-06 | 4 | 5 | True | SR3 |

### Wear Events
| event_id | item | category | revision | wear_date | evidence_ref | record_type |
|---|---|---|---|---|---|---|
| E1 | ITEM-A | CAT-A | V1 | 2027-01-02 | ER1 | wear |
| E2 | ITEM-A | CAT-A | V1 | 2027-01-06 | ER2 | wear |
| E3 | ITEM-C | CAT-C | V1 | 2027-01-06 | ER3 | wear |
| E4 | — | CAT-C | V1 | 2027-01-06 | ER4 | wear |
| — | — | — | — | — | — | — |

ITEM-A two distinct verified wear days, calculated closing 12 matches; ITEM-B explicit complete zero events matches zero; ITEM-C held.

| key | state | opening_count | closing_count | observed_days | calculated_closing | difference | evidence_refs |
|---|---|---|---|---|---|---|---|
| ITEM-A/CAT-A/V1/2027-01-01/2027-01-06 | matched_recorded | 10 | 12 | 2 | 12 | 0 | ['SR1', 'ER1', 'ER2'] |
| ITEM-B/CAT-B/V1/2027-01-01/2027-01-06 | matched_recorded | 0 | 0 | 0 | 0 | 0 | ['SR2'] |
| ITEM-C/CAT-C/V1/2027-01-01/2027-01-06 | held_missing_admin | 4 | 5 | — | — | — | ['SR3', 'ER3'] |

## Related templates
- [[Templates/Expected Items|Expected Items]]
- [[Templates/Item Observations|Item Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Wardrobe Item Wear Day Count Reconcile Worksheet|Wardrobe Item Wear Day Count Reconcile Worksheet]]
- [[Home]]
