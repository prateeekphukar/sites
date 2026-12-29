---
kit_id: "utility-bill-period-coverage-audit-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Cycles

| cycle_id | service | unit | version | start | end | scope_ref |
|---|---|---|---|---|---|---|
| C1 | SERV-A | unit-A | V1 | 2027-01-01 | 2027-01-11 | SC1 |
| — | SERV-B | unit-B | V1 | 2027-01-01 | 2027-01-11 | SC2 |

### Bill Periods

| bill_id | service | unit | version | start | end | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| B1 | SERV-A | unit-A | V1 | 2027-01-01 | 2027-01-05 | BR1 | bill |
| B2 | SERV-A | unit-A | V1 | 2027-01-04 | 2027-01-07 | BR2 | bill |
| B3 | SERV-A | unit-A | V1 | 2027-01-08 | 2027-01-11 | BR3 | bill |
| B4 | — | unit-A | V1 | 2027-01-08 | 2027-01-11 | BR4 | bill |
| — | — | — | — | — | — | — | — |

### Hand-calculated expected review

SERV-A has 9 of 10 covered days, 1 uncovered and 1 overlapped; SERV-B held.

| key | state | expected_days | covered_days | gap_days | overlap_days | gaps | overlaps | evidence_refs |
|---|---|---|---|---|---|---|---|---|
| SERV-A/unit-A/V1/2027-01-01/2027-01-11 | coverage_conflict | 10 | 9 | 1 | 1 | ['2027-01-07/2027-01-08'] | ['2027-01-04/2027-01-05'] | ['SC1', 'BR1', 'BR2', 'BR3'] |
| SERV-B/unit-B/V1/2027-01-01/2027-01-11 | held_missing_admin | 10 | — | — | — | [] | [] | ['SC2'] |

Known aggregate counts: held_count=1, unidentified_partial_rows=1, known_cycle_count=2, assessed_cycle_count=1. Explicit null denotes undefined; not zero. No action or real outcome verification.

## Related templates
- [[Templates/Cycles|Cycles]]
- [[Templates/Bill Periods|Bill Periods]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Home]]
