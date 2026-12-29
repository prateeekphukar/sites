---
kit_id: "decorative-print-spool-usage-balance-reconcile-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Declared context

decorative_only=True

### Scopes

| scope_id | spool | revision | start | end | opening_g | closing_g | complete_log | no_usage_affirmed | scope_ref |
|---|---|---|---|---|---|---|---|---|---|
| S1 | SP-A | V1 | 2027-01-01 | 2027-01-06 | 100 | 60 | True | False | SR1 |
| S2 | SP-B | V1 | 2027-01-01 | 2027-01-06 | 30 | 30 | True | True | SR2 |
| — | SP-C | V1 | 2027-01-01 | 2027-01-06 | 50 | 40 | True | False | SR3 |

### Usage Events

| event_id | spool | revision | date | job_alias | job_state | used_g | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| E1 | SP-A | V1 | 2027-01-02 | ORN-A | completed | 25 | ER1 | usage |
| E2 | SP-A | V1 | 2027-01-06 | TAG-A | abandoned | 10 | ER2 | usage |
| E3 | SP-C | V1 | 2027-01-06 | ORN-B | completed | 10 | ER3 | usage |
| E4 | — | V1 | 2027-01-06 | TAG-B | completed | 5 | ER4 | usage |
| — | — | — | — | — | — | — | — | — |

### Hand-calculated expected review

SP-A used 35 g, calculated closing 65 g vs observed 60, +5 difference; SP-B explicit no usage matches; SP-C held missing admin.

| key | state | opening_g | observed_closing_g | recorded_usage_g | calculated_closing_g | difference_g | evidence_refs |
|---|---|---|---|---|---|---|---|
| SP-A/V1/2027-01-01/2027-01-06 | difference_recorded | 100 | 60 | 35 | 65 | 5 | ['SR1', 'ER1', 'ER2'] |
| SP-B/V1/2027-01-01/2027-01-06 | matched_recorded | 30 | 30 | 0 | 30 | 0 | ['SR2'] |
| SP-C/V1/2027-01-01/2027-01-06 | held_missing_admin | 50 | 40 | — | — | — | ['SR3', 'ER3'] |

needs_user_approval=False, held_count=1, unidentified_partial_rows=1, known_scope_count=3, assessed_count=2. Null is not zero.

## Companion workflow: Decorative Print Batch Piece Outcome Reconcile

decorative_only=True, batch_alias=BATCH-A, revision=V1, numeric_complete_affirmed=True, declared_attempted=3, declared_accepted=2, declared_rejected=1

### Expected Pieces
| requirement_id | piece | revision | requirement_ref |
|---|---|---|---|
| R1 | ORN-A | V1 | QR1 |
| R2 | ORN-B | V1 | QR2 |
| R3 | TAG-A | V1 | QR3 |
| — | TAG-B | V1 | QR4 |

### Piece Observations
| observation_id | piece | revision | outcome | evidence_ref | record_type |
|---|---|---|---|---|---|
| O1 | ORN-A | V1 | accepted | ER1 | observation |
| O2 | ORN-B | V1 | rejected | ER2 | observation |
| O3 | TAG-A | V1 | not_produced | ER3 | observation |
| O4 | TAG-B | V1 | accepted | ER4 | observation |
| O5 | — | V1 | accepted | ER5 | observation |
| — | — | — | — | — | — |

Three individually evidenced outcomes; one known missing admin held and unidentified row; aggregate comparison null.

| key | state | evidence_refs |
|---|---|---|
| ORN-A/V1 | accepted_recorded | ['QR1', 'ER1'] |
| ORN-B/V1 | rejected_recorded | ['QR2', 'ER2'] |
| TAG-A/V1 | not_produced_recorded | ['QR3', 'ER3'] |
| TAG-B/V1 | held_missing_admin | ['QR4', 'ER4'] |

## Related templates
- [[Templates/Scopes|Scopes]]
- [[Templates/Usage Events|Usage Events]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Decorative Print Batch Piece Outcome Reconcile Worksheet|Decorative Print Batch Piece Outcome Reconcile Worksheet]]
- [[Home]]
