---
kit_id: "newsletter-issue-block-order-evidence-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Declared context

issue_alias=ISS-A, revision=V1

### Expected Blocks

| requirement_id | block | revision | role | ordinal | requirement_status | requirement_ref |
|---|---|---|---|---|---|---|
| R1 | BL-A | V1 | ROLE-A | 1 | required | QR1 |
| R2 | BL-B | V1 | ROLE-B | 2 | required | QR2 |
| — | BL-C | V1 | ROLE-C | 3 | required | QR3 |
| R4 | BL-D | V1 | ROLE-D | 4 | optional | QR4 |

### Observed Blocks

| observation_id | block | revision | role | ordinal | evidence_ref | record_type |
|---|---|---|---|---|---|---|
| O1 | BL-A | V1 | ROLE-A | 1 | ER1 | observation |
| O2 | BL-B | V1 | ROLE-B | 3 | ER2 | observation |
| O3 | BL-C | V1 | ROLE-C | 3 | ER3 | observation |
| O4 | — | V1 | ROLE-D | 4 | ER4 | observation |
| — | — | — | — | — | — | — |

### Hand-calculated expected review

One of three known required block keys matched; order conflict and missing admin held. One optional block excluded from denominator.

| key | state | evidence_refs |
|---|---|---|
| BL-A/V1 | matched_recorded | ['QR1', 'ER1'] |
| BL-B/V1 | held_order_conflict | ['QR2', 'ER2', 'ER3'] |
| BL-C/V1 | held_missing_admin | ['QR3', 'ER3'] |

needs_user_approval=False, held_count=2, unidentified_partial_rows=1, known_required_count=3, matched_count=1, optional_count=1, excluded_count=0. Null is not zero.

## Companion workflow: Newsletter Link Slot Destination Reconcile

issue_alias=ISS-A, revision=V1

### Expected Slots
| requirement_id | slot | revision | status | expected_target | purpose | requirement_ref |
|---|---|---|---|---|---|---|
| R1 | SLOT-A | V1 | link | DEST-A | PURPOSE-A | QR1 |
| R2 | SLOT-B | V1 | link | DEST-B | PURPOSE-B | QR2 |
| — | SLOT-C | V1 | link | DEST-C | PURPOSE-C | QR3 |
| R4 | SLOT-D | V1 | no_link | — | PURPOSE-D | QR4 |

### Observed Slots
| observation_id | slot | revision | observed_target | purpose | observed_status | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | SLOT-A | V1 | DEST-A | PURPOSE-A | link | ER1 | observation |
| O2 | SLOT-B | V1 | DEST-X | PURPOSE-B | link | ER2 | observation |
| O3 | SLOT-C | V1 | DEST-C | PURPOSE-C | link | ER3 | observation |
| O4 | SLOT-D | V1 | — | PURPOSE-D | no_link | ER4 | observation |
| O5 | — | V1 | DEST-A | PURPOSE-A | link | ER5 | observation |
| — | — | — | — | — | — | — | — |

One of three known required link slots matched; destination mismatch and missing admin held; one explicit no-link verified separately.

| key | state | evidence_refs |
|---|---|---|
| SLOT-A/V1 | matched_recorded | ['QR1', 'ER1'] |
| SLOT-B/V1 | held_destination_difference | ['QR2', 'ER2'] |
| SLOT-C/V1 | held_missing_admin | ['QR3', 'ER3'] |

## Related templates
- [[Templates/Expected Blocks|Expected Blocks]]
- [[Templates/Observed Blocks|Observed Blocks]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Newsletter Link Slot Destination Reconcile Worksheet|Newsletter Link Slot Destination Reconcile Worksheet]]
- [[Home]]
