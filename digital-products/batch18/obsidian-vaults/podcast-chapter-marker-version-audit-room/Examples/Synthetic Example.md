---
kit_id: "podcast-chapter-marker-version-audit-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Declared context

final_revision=V2, duration_ms=120000, first_zero_required=True, min_spacing_ms=10000

### Expected Chapters

| chapter_id | chapter | revision | position | requirement_ref |
|---|---|---|---|---|
| C1 | CH-A | V2 | 1 | QR1 |
| C2 | CH-B | V2 | 2 | QR2 |
| — | CH-C | V2 | 3 | QR3 |

### Markers

| marker_id | chapter | revision | start_ms | evidence_ref | record_type |
|---|---|---|---|---|---|
| M1 | CH-A | V2 | 0 | ER1 | marker |
| M2 | CH-B | V2 | 40000 | ER2 | marker |
| M3 | CH-C | V2 | 80000 | ER3 | marker |
| M4 | — | V2 | 90000 | ER4 | marker |
| — | — | — | — | — | — |

### Hand-calculated expected review

Two of three known chapter positions have individually verified markers; full order not verified.

| key | state | start_ms | evidence_refs |
|---|---|---|---|
| CH-A/V2 | marker_recorded | 0 | ['QR1', 'ER1'] |
| CH-B/V2 | marker_recorded | 40000 | ['QR2', 'ER2'] |
| CH-C/V2 | held_missing_admin | — | ['QR3', 'ER3'] |

needs_user_approval=False, held_count=1, unidentified_partial_rows=1, known_chapter_count=3, verified_marker_count=2, full_order_verified=False. Null is not zero.

## Companion workflow: Podcast Platform Release Field Reconcile

episode_revision=V2

### Expected Platforms
| requirement_id | platform | revision | title_alias | duration_ms | episode_number | artwork_alias | desired_state | requirement_ref |
|---|---|---|---|---|---|---|---|---|
| R1 | PLAT-A | V2 | TITLE-X | 100000 | 4 | ART-X | published | QR1 |
| R2 | PLAT-B | V2 | TITLE-X | 100000 | 4 | ART-X | published | QR2 |
| — | PLAT-C | V2 | TITLE-X | 100000 | 4 | ART-X | scheduled | QR3 |

### Platform Observations
| observation_id | platform | revision | title_alias | duration_ms | episode_number | artwork_alias | recorded_state | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|
| O1 | PLAT-A | V2 | TITLE-X | 100000 | 4 | ART-X | published | ER1 | observation |
| O2 | PLAT-B | V2 | TITLE-X | 100000 | 4 | ART-X | not_published | ER2 | observation |
| O3 | PLAT-C | V2 | TITLE-X | 100000 | 4 | ART-X | scheduled | ER3 | observation |
| O4 | — | V2 | TITLE-X | 100000 | 4 | ART-X | unknown | ER4 | observation |
| — | — | — | — | — | — | — | — | — | — |

Two of three required platforms comparable; one exact match and one recorded not-published differs from required published.

| key | state | mismatched_fields | evidence_refs |
|---|---|---|---|
| PLAT-A/V2 | matched_recorded | [] | ['QR1', 'ER1'] |
| PLAT-B/V2 | field_difference | ['release_state'] | ['QR2', 'ER2'] |
| PLAT-C/V2 | held_missing_admin | [] | ['QR3', 'ER3'] |

## Related templates
- [[Templates/Expected Chapters|Expected Chapters]]
- [[Templates/Markers|Markers]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Podcast Platform Release Field Reconcile Worksheet|Podcast Platform Release Field Reconcile Worksheet]]
- [[Home]]
