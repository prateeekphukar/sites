---
kit_id: "freelance-rate-version-window-minute-split-room"
status: draft
review_date:
---
# Freelance Rate Version Window Minute Split Worksheet

> [!info] Review fictional point-per-minute effective version windows and independent split totals.

## Scope (explicit)
- session:
- client_alias:
- project:
- start:
- end:
- complete_windows:

### version_windows
| window_id | session | client_alias | project | version | start | end | points_per_minute | evidence | record_type |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

### recorded_breakdown
| record_id | session | client_alias | project | version | minutes | points | evidence | record_type |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### recorded_total
| record_id | session | total_points | evidence | record_type |
|---|---|---|---|---|
| | | | | |

### Results
| key | state | v1_minutes | v2_minutes | covered_minutes | gap_minutes | overlap_minutes | v1_points | v2_points | calculated_total_points | recorded_total_points | total_difference | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | |

known_session_count:  
coherent_calculation_count:  
matched_count:  
held_count:  
unidentified_partial_rows:  

## Verification gate
- [ ] Synthetic session/client/project and positive half-open [start,end) integer minutes bounded0..2880. Exactly two distinct independently evidenced version windows with unique IDs/ref, exact scope, positive duration and nonnegative whole fictional points/minute (zero valid). No cash/currency/rate advice, contractual policy, actual work or invoices. Explicit complete_windows true, duplicate/unknown/partial/wrong scope held; blank ignored.
- [ ] Clip each valid window to session for intersected length, compute covered union and intersected overlap, gap=session length−union. Clipping declared window to session permitted; invalid bounds not. Require exactly-one coverage every minute (gap=overlap=0), both distinct version windows; if not, show coverage diagnostics but point totals null. If coherent, multiply per version intersected minutes×points; sum contributions, never all latest version.
- [ ] Independent breakdown exactly each known version with unique ID/ref, minutes and points plus independent total with evidence. Exact scope/version, compare both and calculated total−recorded; missing/unknown/conflicting breakdown held, arithmetic coherent can shown separately. Complete match only all exact, no actual rate or payment action.

## Counterexamples
- Session[0,60), V1[0,30)×2 V2[30,60)×3: 30×2+30×3=150, not latest180.
- V1[0,40), V2[30,60): 10 overlap, union60; point totals null.
- V1[0,25), V2[35,60): 10 gap; points null.
- Explicit point rate zero, wrong recorded breakdown or duplicate evidence: Zero valid; compare records exact; held mismatch/invalid.

## Links
- [[Templates/Freelance Rounding Level Minute Comparison Worksheet|Freelance Rounding Level Minute Comparison Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
