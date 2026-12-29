---
kit_id: "pottery-studio-piece-pickup-evidence-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Declared context

decorative_only=True, studio_alias=STUDIO-A, batch_alias=BATCH-A, revision=V1, earliest_observed=2027-01-06T09:00:00Z, cutoff=2027-01-06T12:00:00Z

### Expected Pieces

| requirement_id | piece | owner_alias | revision | requirement_ref |
|---|---|---|---|---|
| R1 | PIECE-A | OWNER-A | V1 | QR1 |
| R2 | PIECE-B | OWNER-B | V1 | QR2 |
| — | PIECE-C | OWNER-C | V1 | QR3 |

### Pickup Observations

| observation_id | piece | owner_alias | revision | state | observed_utc | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| O1 | PIECE-A | OWNER-A | V1 | collected | 2027-01-06T10:00:00Z | ER1 | observation |
| O2 | PIECE-B | OWNER-B | V1 | waiting | 2027-01-06T10:30:00Z | ER2 | observation |
| O3 | PIECE-C | OWNER-C | V1 | missing | 2027-01-06T11:00:00Z | ER3 | observation |
| O4 | — | OWNER-C | V1 | waiting | 2027-01-06T11:00:00Z | ER4 | observation |
| — | — | — | — | — | — | — | — |

### Hand-calculated expected review

Two of three known required pickups assessed, one collected and one waiting; missing admin held.

| key | state | evidence_refs |
|---|---|---|
| PIECE-A/OWNER-A/V1 | collected_recorded | ['QR1', 'ER1'] |
| PIECE-B/OWNER-B/V1 | waiting_recorded | ['QR2', 'ER2'] |
| PIECE-C/OWNER-C/V1 | held_missing_admin | ['QR3', 'ER3'] |

needs_user_approval=False, held_count=1, unidentified_partial_rows=1, known_required_count=3, assessed_count=2, collected_count=1. Null is not zero.

## Companion workflow: Pottery Test Tile Record Identity Reconcile

decorative_only=True

### Expected Tiles
| requirement_id | tile | revision | source_alias | tag | appearance_alias | expected_ref |
|---|---|---|---|---|---|---|
| R1 | TILE-A | V1 | SRC-A | TAG-A | COLOR-A | QR1 |
| R2 | TILE-B | V1 | SRC-A | TAG-B | COLOR-B | QR2 |
| — | TILE-C | V1 | SRC-B | TAG-C | COLOR-C | QR3 |

### Tile Observations
| observation_id | tile | revision | source_alias | tag | appearance_alias | outcome | observed_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| O1 | TILE-A | V1 | SRC-A | TAG-A | COLOR-A | present | ER1 | observation |
| O2 | TILE-B | V1 | SRC-A | TAG-X | COLOR-B | present | ER2 | observation |
| O3 | TILE-C | V1 | SRC-B | TAG-C | — | not_recorded | ER3 | observation |
| O4 | — | V1 | SRC-B | TAG-C | — | not_recorded | ER4 | observation |
| — | — | — | — | — | — | — | — | — |

One of three known tile records matches; one tag mismatch held; one missing admin held.

| key | state | mismatched_fields | evidence_refs |
|---|---|---|---|
| TILE-A/V1/SRC-A | matched_recorded | [] | ['QR1', 'ER1'] |
| TILE-B/V1/SRC-A | held_identity_mismatch | ['tag'] | ['QR2', 'ER2'] |
| TILE-C/V1/SRC-B | held_missing_admin | [] | ['QR3', 'ER3'] |

## Related templates
- [[Templates/Expected Pieces|Expected Pieces]]
- [[Templates/Pickup Observations|Pickup Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Pottery Test Tile Record Identity Reconcile Worksheet|Pottery Test Tile Record Identity Reconcile Worksheet]]
- [[Home]]
