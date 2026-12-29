# Synthetic Example

All work records and policies fabricated; no actual billed time or payment claims.

## Freelance Session Boundary Pause Net Split

Scope: scope=SCOPE-A; session=SES-A; start=1410; end=1470; boundary=1440; complete_pause_inventory=true; no_pauses_affirmed=false

### pause_records
| pause_id | session | start | end | evidence | record_type |
|---|---|---|---|---|---|
| P1 | SES-A | 1420 | 1440 | PE1 | pause |
| P2 | SES-A | 1430 | 1450 | PE2 | pause |
| — | — | — | — | — | — |

### recorded_split
| record_id | session | before_minutes | after_minutes | evidence | record_type |
|---|---|---|---|---|---|
| R1 | SES-A | 20 | 10 | RE1 | recorded_split |

### Expected review
| key | state | before_elapsed | after_elapsed | before_pause_union | after_pause_union | calculated_before | calculated_after | calculated_total | recorded_before | recorded_after | difference_before | difference_after | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SES-A | held_side_difference | 30 | 30 | 20 | 10 | 10 | 20 | 30 | 20 | 10 | -10 | 10 | PE1, PE2, RE1 |

Elapsed30+30; overlapping pause union20+10; net10+20=30. Recorded20+10 same total but deltas −10/+10 held.
Metrics: known_session_count=1; coherent_calculation_count=1; matched_count=0; held_count=1; unidentified_partial_rows=0.

### Counterexamples
- [1410,1470), boundary1440, pause[1430,1450): Net20 before +20 after; not all40 to one day.
- Overlapping pauses [1420,1440),[1430,1450): Union before20, after10; net10+20=30.
- Recorded20+10 has same net30: Hold side difference; -10/+10.
- Empty inventory without affirmation, duplicate/unknown/missing evidence: Held; no guessed pause.

## Freelance Overlap Exclusive Minute Allocation

Scope: report_window_start=0; report_window_end=90; work_alias=WORK-A; complete_pair=true

### sessions
| record_id | work_alias | project | start | end | evidence | record_type |
|---|---|---|---|---|---|---|
| A | WORK-A | PROJ-A | 0 | 60 | ER1 | session |
| B | WORK-A | PROJ-B | 30 | 90 | ER2 | session |

### Expected review
| key | state | duration_a | duration_b | contested_minutes | exclusive_a | exclusive_b | union_minutes | evidence_refs |
|---|---|---|---|---|---|---|---|---|
| WORK-A | contested_recorded | 60 | 60 | 30 | 30 | 30 | 90 | ER1, ER2 |

A60 B60 contested30 exclusive30+30 union90, not 120; ambiguous minutes unallocated.
Metrics: known_pair_count=1; assessed_count=1; held_count=0; unidentified_partial_rows=0.

### Counterexamples
- [0,60), [30,90): Dur60 each, exclusive30 each, contested30, union90 not120.
- Touching [0,30),[30,60): Zero contested; positive exclusive each.
- Same project or outside window: Hold pair; no guessed allocation.
- Duplicate/missing admin/evidence or third interval: Hold pair, no silent drop.

## Related templates
- [[Templates/Freelance Session Boundary Pause Net Split Worksheet|Freelance Session Boundary Pause Net Split Worksheet]]
- [[Templates/Freelance Overlap Exclusive Minute Allocation Worksheet|Freelance Overlap Exclusive Minute Allocation Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
