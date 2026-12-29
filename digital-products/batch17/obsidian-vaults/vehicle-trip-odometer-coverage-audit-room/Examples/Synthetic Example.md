---
kit_id: "vehicle-trip-odometer-coverage-audit-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

### Intervals

| interval_id | vehicle | unit | version | opening | closing | scope_ref |
|---|---|---|---|---|---|---|
| I1 | VEH-A | km | V1 | 100 | 150 | SC1 |
| — | VEH-B | km | V1 | 200 | 210 | SC2 |

### Trip Observations

| trip_id | vehicle | unit | version | start | end | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| T1 | VEH-A | km | V1 | 100 | 120 | TR1 | trip |
| T2 | VEH-A | km | V1 | 115 | 130 | TR2 | trip |
| T3 | VEH-A | km | V1 | 140 | 150 | TR3 | trip |
| T4 | VEH-A | km | V1 | 135 | 135 | TR4 | trip |
| T5 | — | km | V1 | 140 | 150 | TR5 | trip |
| — | — | — | — | — | — | — | — |

### Hand-calculated expected review

VEH-A declared 50 km: covered 40, gap 10, overlap 5, one evidenced zero trip; VEH-B held missing admin.

| key | state | declared_distance | covered_distance | gap_distance | overlap_distance | zero_trip_count | evidence_refs |
|---|---|---|---|---|---|---|---|
| VEH-A/km/V1/100/150 | coverage_conflict | 50 | 40 | 10 | 5 | 1 | ['SC1', 'TR1', 'TR2', 'TR3', 'TR4'] |
| VEH-B/km/V1/200/210 | held_missing_admin | 10 | — | — | — | 0 | ['SC2'] |

held_count=1, unidentified_partial_rows=1, known_interval_count=2, assessed_count=1. Null is not zero.

## Companion workflow: Vehicle Full Fill Interval Fuel Evidence

### Intervals
| interval_id | vehicle | version | distance_unit | volume_unit | opening_anchor | closing_anchor | opening_odometer | closing_odometer | reference_ref |
|---|---|---|---|---|---|---|---|---|---|
| I1 | VEH-A | V1 | km | L | A1 | A3 | 100 | 200 | SC1 |
| I2 | VEH-B | V1 | km | L | B1 | B2 | 50 | 50 | SC2 |
| — | VEH-C | V1 | km | L | C1 | C2 | 20 | 70 | SC3 |

### Fill Observations
| fill_id | vehicle | version | distance_unit | volume_unit | anchor | odometer | volume | fill_type | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|---|
| F1 | VEH-A | V1 | km | L | A1 | 100 | 30 | full | ER1 | fill |
| F2 | VEH-A | V1 | km | L | A2 | 150 | 5 | partial | ER2 | fill |
| F3 | VEH-A | V1 | km | L | A3 | 200 | 10 | full | ER3 | fill |
| F4 | VEH-B | V1 | km | L | B1 | 50 | 12 | full | ER4 | fill |
| F5 | VEH-B | V1 | km | L | B2 | 50 | 3 | full | ER5 | fill |
| F6 | — | V1 | km | L | C2 | 70 | 2 | full | ER6 | fill |
| — | — | — | — | — | — | — | — | — | — | — |

VEH-A 100 km, included volume 15 L, ratio .15 L/km; VEH-B zero distance and VEH-C missing admin held.

| key | state | distance | included_volume | volume_per_distance | evidence_refs |
|---|---|---|---|---|---|
| VEH-A/V1/km/L/A1/A3 | ratio_recorded | 100 | 15 | 0.15 | ['SC1', 'ER1', 'ER2', 'ER3'] |
| VEH-B/V1/km/L/B1/B2 | held_zero_distance | 0 | — | — | ['SC2', 'ER4', 'ER5'] |
| VEH-C/V1/km/L/C1/C2 | held_missing_admin | 50 | — | — | ['SC3'] |

## Related templates
- [[Templates/Intervals|Intervals]]
- [[Templates/Trip Observations|Trip Observations]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Vehicle Full Fill Interval Fuel Evidence Worksheet|Vehicle Full Fill Interval Fuel Evidence Worksheet]]
- [[Home]]
