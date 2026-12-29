---
kit_id: "backup-snapshot-window-evidence-audit-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Declared context

dataset_alias=DATA-A, policy_revision=V1

### Expected Windows

| requirement_id | window | revision | start | end | expected_status | requirement_ref |
|---|---|---|---|---|---|---|
| R1 | WIN-A | V1 | 2027-01-06T09:00:00Z | 2027-01-06T10:00:00Z | required | QR1 |
| R2 | WIN-B | V1 | 2027-01-06T10:00:00Z | 2027-01-06T11:00:00Z | required | QR2 |
| — | WIN-C | V1 | 2027-01-06T11:00:00Z | 2027-01-06T12:00:00Z | required | QR3 |
| R4 | WIN-D | V1 | 2027-01-06T12:00:00Z | 2027-01-06T13:00:00Z | optional | QR4 |

### Completion Observations

| observation_id | window | revision | completion | observed_utc | snapshot_alias | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | WIN-A | V1 | succeeded | 2027-01-06T09:30:00Z | SNAP-A | ER1 | observation |
| O2 | WIN-B | V1 | failed | 2027-01-06T10:30:00Z | REF-B | ER2 | observation |
| O3 | WIN-C | V1 | not_run | 2027-01-06T11:30:00Z | REF-C | ER3 | observation |
| O4 | — | V1 | succeeded | 2027-01-06T12:00:00Z | SNAP-D | ER4 | observation |
| — | — | — | — | — | — | — | — |

### Hand-calculated expected review

Two of three known required windows assessed, one explicit succeeded and one failed; known missing admin held, optional separate.

| key | state | evidence_refs |
|---|---|---|
| WIN-A/V1 | succeeded_recorded | ['QR1', 'ER1'] |
| WIN-B/V1 | failed_recorded | ['QR2', 'ER2'] |
| WIN-C/V1 | held_missing_admin | ['QR3', 'ER3'] |

needs_user_approval=False, held_count=1, unidentified_partial_rows=1, known_required_count=3, assessed_count=2, succeeded_count=1, optional_count=1. Null is not zero.

## Companion workflow: Backup Restore Sample Verification Coverage

run_alias=RUN-A, run_revision=V1, snapshot_alias=SNAP-A

### Required Samples
| requirement_id | object_alias | run_revision | snapshot_alias | expected_bytes | expected_label | requirement_ref |
|---|---|---|---|---|---|---|
| R1 | OBJ-A | V1 | SNAP-A | 0 | LABEL-A | QR1 |
| R2 | OBJ-B | V1 | SNAP-A | 5 | LABEL-B | QR2 |
| R3 | OBJ-C | V1 | SNAP-A | 10 | LABEL-C | QR3 |
| — | OBJ-D | V1 | SNAP-A | 2 | LABEL-D | QR4 |

### Sample Observations
| observation_id | object_alias | run_revision | snapshot_alias | state | observed_bytes | observed_label | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| O1 | OBJ-A | V1 | SNAP-A | retrieved | 0 | LABEL-A | ER1 | observation |
| O2 | OBJ-B | V1 | SNAP-A | retrieved | 5 | LABEL-X | ER2 | observation |
| O3 | OBJ-C | V1 | SNAP-A | not_retrieved | — | — | ER3 | observation |
| O4 | OBJ-D | V1 | SNAP-A | retrieved | 2 | LABEL-D | ER4 | observation |
| O5 | — | V1 | SNAP-A | retrieved | 0 | LABEL-A | ER5 | observation |
| — | — | — | — | — | — | — | — | — |

Three of four known required objects assessed; zero-byte exact match, one label difference, one explicit not retrieved, one missing admin held.

| key | state | observed_bytes | mismatched_fields | evidence_refs |
|---|---|---|---|---|
| OBJ-A/V1/SNAP-A | matched_recorded | 0 | [] | ['QR1', 'ER1'] |
| OBJ-B/V1/SNAP-A | field_difference | 5 | ['label'] | ['QR2', 'ER2'] |
| OBJ-C/V1/SNAP-A | not_retrieved_recorded | — | [] | ['QR3', 'ER3'] |
| OBJ-D/V1/SNAP-A | held_missing_admin | — | [] | ['QR4', 'ER4'] |

## Related templates
- [[Templates/Expected Windows|Expected Windows]]
- [[Templates/Completion Observations|Completion Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Backup Restore Sample Verification Coverage Worksheet|Backup Restore Sample Verification Coverage Worksheet]]
- [[Home]]
