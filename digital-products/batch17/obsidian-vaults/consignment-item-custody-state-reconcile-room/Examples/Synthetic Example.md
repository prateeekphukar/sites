---
kit_id: "consignment-item-custody-state-reconcile-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Authorities

| authority_id | item | owner | venue | version | initial_state | authority_ref |
|---|---|---|---|---|---|---|
| A1 | I-A | O-A | V-A | R1 | awaiting_intake | AR1 |
| A2 | I-B | O-B | V-A | R1 | awaiting_intake | AR2 |
| — | I-C | O-C | V-B | R1 | awaiting_intake | AR3 |

### Custody Events

| event_id | item | owner | venue | version | event_utc | event_type | from_state | to_state | evidence_ref |
|---|---|---|---|---|---|---|---|---|---|
| E1 | I-A | O-A | V-A | R1 | 2027-01-05T09:00:00Z | intake | awaiting_intake | in_custody | ER1 |
| E2 | I-A | O-A | V-A | R1 | 2027-01-06T09:00:00Z | sold | in_custody | sold_recorded | ER2 |
| E3 | I-B | O-B | V-A | R1 | 2027-01-06T09:00:00Z | returned | awaiting_intake | returned_recorded | ER3 |
| E4 | I-C | O-C | V-B | R1 | 2027-01-06T09:00:00Z | intake | awaiting_intake | in_custody | ER4 |
| E5 | — | O-A | V-A | R1 | 2027-01-06T09:00:00Z | intake | awaiting_intake | in_custody | ER5 |
| — | — | — | — | — | — | — | — | — | — |

### Hand-calculated expected review

One of three known authority tuples has a consistent recorded chronology; two held.

| key | state | recorded_custody | event_count | evidence_refs |
|---|---|---|---|---|
| I-A/O-A/V-A/R1 | reconciled_recorded | sold_recorded | 2 | ['AR1', 'ER1', 'ER2'] |
| I-B/O-B/V-A/R1 | held_transition | — | 0 | ['AR2', 'ER3'] |
| I-C/O-C/V-B/R1 | held_missing_admin | — | 0 | ['AR3', 'ER4'] |

held_count=2, unidentified_partial_rows=1, known_authority_count=3, assessed_count=1. Null is not zero.

## Companion workflow: Consignment Sale Statement Line Coverage

### Expected Sales
| sale_id | item | owner | venue | version | period_start | period_end | currency | expected_minor | sale_ref |
|---|---|---|---|---|---|---|---|---|---|
| S1 | I-A | O-A | V-A | R1 | 2027-01-01 | 2027-02-01 | USD | 1200 | SR1 |
| S2 | I-B | O-B | V-A | R1 | 2027-01-01 | 2027-02-01 | USD | -200 | SR2 |
| — | I-C | O-C | V-A | R1 | 2027-01-01 | 2027-02-01 | USD | 0 | SR3 |

### Statement Lines
| line_id | item | owner | venue | version | period_start | period_end | currency | observed_minor | line_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|---|
| L1 | I-A | O-A | V-A | R1 | 2027-01-01 | 2027-02-01 | USD | 1200 | LR1 | statement_line |
| L2 | I-B | O-B | V-A | R1 | 2027-01-01 | 2027-02-01 | USD | -150 | LR2 | statement_line |
| L3 | I-C | O-C | V-A | R1 | 2027-01-01 | 2027-02-01 | USD | 0 | LR3 | statement_line |
| L4 | — | O-C | V-A | R1 | 2027-01-01 | 2027-02-01 | USD | 0 | LR4 | statement_line |
| — | — | — | — | — | — | — | — | — | — | — |

Two of three known expected sale keys assessed; one exact, one +50 minor-unit difference; one missing admin held.

| key | state | expected_minor | observed_minor | difference_minor | evidence_refs |
|---|---|---|---|---|---|
| I-A/O-A/V-A/R1/2027-01-01/2027-02-01/USD | matched_recorded | 1200 | 1200 | 0 | ['SR1', 'LR1'] |
| I-B/O-B/V-A/R1/2027-01-01/2027-02-01/USD | difference_recorded | -200 | -150 | 50 | ['SR2', 'LR2'] |
| I-C/O-C/V-A/R1/2027-01-01/2027-02-01/USD | held_missing_admin | 0 | — | — | ['SR3', 'LR3'] |

## Related templates
- [[Templates/Authorities|Authorities]]
- [[Templates/Custody Events|Custody Events]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Consignment Sale Statement Line Coverage Worksheet|Consignment Sale Statement Line Coverage Worksheet]]
- [[Home]]
