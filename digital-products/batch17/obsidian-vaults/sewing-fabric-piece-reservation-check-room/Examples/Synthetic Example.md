---
kit_id: "sewing-fabric-piece-reservation-check-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Available Pieces

| piece_id | piece | unit | length | width | reference_ref |
|---|---|---|---|---|---|
| P1 | FAB-A | mm | 1000 | 400 | PR1 |
| P2 | FAB-B | mm | 500 | 200 | PR2 |
| — | FAB-C | cm | 60 | 30 | PR3 |

### Reservations

| reservation_id | piece | reservation_key | unit | length | width | status | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| R1 | FAB-A | RES-A | mm | 300 | 200 | reserved | RR1 | reservation |
| R2 | FAB-A | RES-B | mm | 500 | 400 | reserved | RR2 | reservation |
| R3 | FAB-B | RES-C | mm | 300 | 250 | reserved | RR3 | reservation |
| R4 | FAB-C | RES-D | cm | 20 | 20 | reserved | RR4 | reservation |
| R5 | — | RES-E | mm | 1 | 1 | reserved | RR5 | reservation |
| — | — | — | — | — | — | — | — | — |

### Hand-calculated expected review

FAB-A has reserved length 800 mm and 200 mm remaining; FAB-B exceeds width, FAB-C missing admin held.

| key | state | available_length | reserved_length | remaining_length | width_check | evidence_refs |
|---|---|---|---|---|---|---|
| FAB-A/mm | within_recorded_limits | 1000 | 800 | 200 | all_within | ['PR1', 'RR1', 'RR2'] |
| FAB-B/mm | held_width | 500 | — | — | exceeds | ['PR2', 'RR3'] |
| FAB-C/cm | held_missing_admin | 60 | — | — | — | ['PR3', 'RR4'] |

held_count=2, unidentified_partial_rows=1, known_piece_count=3, assessed_count=1. Null is not zero.

## Companion workflow: Sewing Pattern Piece Cut Count Reconcile

### Requirements
| requirement_id | pattern | version | view | piece | required_qty | requirement_ref |
|---|---|---|---|---|---|---|
| R1 | PAT-A | V1 | VIEW-A | PIECE-A | 2 | Q1 |
| R2 | PAT-A | V1 | VIEW-A | PIECE-B | 1 | Q2 |
| — | PAT-A | V1 | VIEW-A | PIECE-C | 4 | Q3 |

### Cut Observations
| cut_id | pattern | version | view | piece | cut_qty | cut_ref | record_type |
|---|---|---|---|---|---|---|---|
| C1 | PAT-A | V1 | VIEW-A | PIECE-A | 1 | E1 | cut_observation |
| C2 | PAT-A | V1 | VIEW-A | PIECE-A | 1 | E2 | cut_observation |
| C3 | PAT-A | V1 | VIEW-A | PIECE-B | 2 | E3 | cut_observation |
| C4 | PAT-A | V1 | VIEW-A | PIECE-C | 4 | E4 | cut_observation |
| C5 | PAT-A | V1 | VIEW-A | — | 1 | E5 | cut_observation |
| — | — | — | — | — | — | — | — |

One of three known required piece keys complete by record; one overage and one missing admin held.

| key | state | required_qty | observed_qty | remaining_qty | evidence_refs |
|---|---|---|---|---|---|
| PAT-A/V1/VIEW-A/PIECE-A | complete_recorded | 2 | 2 | 0 | ['Q1', 'E1', 'E2'] |
| PAT-A/V1/VIEW-A/PIECE-B | held_overage | 1 | — | — | ['Q2', 'E3'] |
| PAT-A/V1/VIEW-A/PIECE-C | held_missing_admin | 4 | — | — | ['Q3', 'E4'] |

## Related templates
- [[Templates/Available Pieces|Available Pieces]]
- [[Templates/Reservations|Reservations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Sewing Pattern Piece Cut Count Reconcile Worksheet|Sewing Pattern Piece Cut Count Reconcile Worksheet]]
- [[Home]]
