---
kit_id: "freelance-session-boundary-pause-net-split-room"
status: draft
review_date:
---
# Freelance Session Boundary Pause Net Split Worksheet

> [!info] Review synthetic session elapsed minutes net of complete pause union split at explicit reporting boundary.

## Scope (explicit)
- scope:
- session:
- start:
- end:
- boundary:
- complete_pause_inventory:
- no_pauses_affirmed:

### pause_records
| pause_id | session | start | end | evidence | record_type |
|---|---|---|---|---|---|
| | | | | | |

### recorded_split
| record_id | session | before_minutes | after_minutes | evidence | record_type |
|---|---|---|---|---|---|
| | | | | | |

### Results
| key | state | before_elapsed | after_elapsed | before_pause_union | after_pause_union | calculated_before | calculated_after | calculated_total | recorded_before | recorded_after | difference_before | difference_after | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | |

known_session_count:  
coherent_calculation_count:  
matched_count:  
held_count:  
unidentified_partial_rows:  

## Verification gate
- [ ] Synthetic bounded integer minute session [start,end), 0..2880 and explicit interior boundary start<boundary<end; no actual person/timecapture, payroll, billing or policy advice. User-declared complete pause inventory; no pauses only explicit complete and no_pauses_affirmed true. Duplicate pause/admin/evidence or missing/partial/unclassified held; all-null row ignored. Each pause exact session, unique ID/evidence, positive duration nested in session; overlapping valid pauses allowed.
- [ ] Compute union of valid pause intervals on each side by clipping to [start,boundary) and [boundary,end), then merging intersections or counting each bounded minute once. For union count elapsed-before minus pause-before and elapsed-after minus pause-after. Sum both net, never assign all to start day or double subtract overlapping pauses. Require complete inventory before arithmetic; contradictory no pause affirmation held. Bounds invalid outside session held, no clipping invalid pauses to qualify.
- [ ] Independent recorded_split exactly one record unique ID/evidence, exact session, explicit nonnegative before and after counts; missing evidence held even coherent arithmetic can be shown separately. Compare both side deltas calculated−recorded; same total but different side holds. No actual time or invoice/action claim.

## Counterexamples
- [1410,1470), boundary1440, pause[1430,1450): Net20 before +20 after; not all40 to one day.
- Overlapping pauses [1420,1440),[1430,1450): Union before20, after10; net10+20=30.
- Recorded20+10 has same net30: Hold side difference; -10/+10.
- Empty inventory without affirmation, duplicate/unknown/missing evidence: Held; no guessed pause.

## Links
- [[Templates/Freelance Overlap Exclusive Minute Allocation Worksheet|Freelance Overlap Exclusive Minute Allocation Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
