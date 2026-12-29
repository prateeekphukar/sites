---
kit_id: "art-commission-stage-version-sequence-audit-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Declared context

commission_alias=COM-A, item_alias=ART-A, revision=V1, cutoff=2027-01-06T13:00:00Z

### Required Stages

| requirement_id | stage | revision | ordinal | status | requirement_ref |
|---|---|---|---|---|---|
| R1 | STAGE-A | V1 | 1 | required | QR1 |
| R2 | STAGE-B | V1 | 2 | required | QR2 |
| — | STAGE-C | V1 | 3 | required | QR3 |
| R4 | STAGE-D | V1 | 4 | optional | QR4 |

### Stage Observations

| observation_id | stage | revision | state | observed_utc | evidence_ref | record_type |
|---|---|---|---|---|---|---|
| O1 | STAGE-A | V1 | accepted | 2027-01-06T10:00:00Z | ER1 | observation |
| O2 | STAGE-B | V1 | accepted | 2027-01-06T09:00:00Z | ER2 | observation |
| O3 | STAGE-C | V1 | rework | 2027-01-06T11:00:00Z | ER3 | observation |
| O4 | — | V1 | draft | 2027-01-06T12:00:00Z | ER4 | observation |
| — | — | — | — | — | — | — |

### Hand-calculated expected review

One of three known required stages accepted by record; later accepted timestamp precedes prerequisite and held; missing admin held; optional separate.

| key | state | recorded_state | evidence_refs |
|---|---|---|---|
| STAGE-A/V1 | accepted_recorded | accepted | ['QR1', 'ER1'] |
| STAGE-B/V1 | held_predecessor | — | ['QR2', 'ER1', 'ER2'] |
| STAGE-C/V1 | held_missing_admin | — | ['QR3', 'ER3'] |

needs_user_approval=False, held_count=2, unidentified_partial_rows=1, known_required_count=3, accepted_count=1, not_accepted_count=0, optional_count=1. Null is not zero.

## Companion workflow: Art Edition Number Delivery Audit

edition_alias=ED-A, revision=V1, edition_size=5

### Expected Numbers
| requirement_id | number | intended_state | version | requirement_ref |
|---|---|---|---|---|
| R1 | 1 | reserved | V1 | QR1 |
| R2 | 2 | delivered | V1 | QR2 |
| — | 3 | delivered | V1 | QR3 |
| R4 | 4 | delivered | V1 | QR4 |

### Issue Records
| issue_id | number | observed_state | version | evidence_ref | record_type |
|---|---|---|---|---|---|
| O1 | 1 | reserved | V1 | ER1 | issue |
| O2 | 2 | void | V1 | ER2 | issue |
| O3 | 3 | delivered | V1 | ER3 | issue |
| O4 | — | reserved | V1 | ER4 | issue |
| O5 | 9 | reserved | V1 | ER5 | issue |
| — | — | — | — | — | — |

Two of four known required numbers assessed, one match and one explicit void difference; one missing admin, one missing issue; one out-of-range extra.

| key | state | intended_state | observed_state | evidence_refs |
|---|---|---|---|---|
| 1/V1 | matched_recorded | reserved | reserved | ['QR1', 'ER1'] |
| 2/V1 | state_difference | delivered | void | ['QR2', 'ER2'] |
| 3/V1 | held_missing_admin | delivered | — | ['QR3', 'ER3'] |
| 4/V1 | missing_issue | delivered | — | ['QR4'] |

## Related templates
- [[Templates/Baseline and Expected Keys|Baseline and Expected Keys]]
- [[Templates/Independent Observations|Independent Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Art Edition Number Delivery Audit Worksheet|Art Edition Number Delivery Audit Worksheet]]
- [[Home]]
