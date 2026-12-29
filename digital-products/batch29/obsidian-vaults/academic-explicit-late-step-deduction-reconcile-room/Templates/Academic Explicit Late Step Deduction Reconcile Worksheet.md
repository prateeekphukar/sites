---
kit_id: "academic-explicit-late-step-deduction-reconcile-room"
status: draft
review_date:
---
# Academic Explicit Late Step Deduction Reconcile Worksheet

> [!info] Audit hypothetical supplied minute-step deduction records with non-increasing protective floor.

## Explicit fictional scope
- scenario:
- revision:
- policy_evidence:
- complete_inventory:

### grade_records
| record_id | scenario | revision | due | submitted | original_earned | maximum | grace | step_length | points_per_step | protective_floor | evidence | record_type |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | |

### adjusted_records
| observation_id | record_id | scenario | revision | reported_adjusted | evidence | record_type |
|---|---|---|---|---|---|---|
| | | | | | | |

### Results
| key | state | post_grace_delay | step_count | nominal_deduction | adjusted_points | actual_deduction | reported_adjusted | difference_points | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

known_record_count:  
coherent_calculation_count:  
matched_count:  
held_count:  
unidentified_partial_rows:  

## Verification gates
- [ ] Synthetic practice record minute offsets due/submitted integer0..100000, original earned≤positive max≤100000, explicit nonnegative grace, positive step length, nonnegative deduction/step and protective floor≤max bounded integer points. Exact scenario/revision, unique record/evidence, explicit supplied policy reference and complete inventory. No actual deadlines, deductions, grades or recommendations. Missing/duplicate/stale/unknown type or malformed fields held; partial separate, blank ignored.
- [ ] Delay=max(0,submitted−due−grace), step_count=ceil(delay/step_length) using integer division, nominal=step_count×points_per_step. adjusted=min(original,max(protective_floor,original−nominal)), actual deduction=original−adjusted. Cap above original is required even when original already below floor; no increase. Grace boundary exact zero delay, not rounded early.
- [ ] Independent adjusted observation unique ID/evidence, exact record/scenario/revision, explicit nonnegative reported adjusted≤maximum. Compare calculated−reported; mismatch held, coherent arithmetic separately shown. Unknown/missing observation held distinct. No grading or policy recommendation.

## Counterexamples
- Original8, delay11, grace10, step60, deduct2: Post-grace1; one step; adjusted6.
- Delay10 equals grace10: No deduction; adjusted8.
- Original3 below protective floor5: Cannot increase; adjusted3, reported5 held.
- Unknown policy, invalid interval/step or missing evidence: Hold no assumed deadline/deduction.

## Links
- [[Templates/Academic Repeat Credit Quality Point Reconcile Worksheet|Academic Repeat Credit Quality Point Reconcile Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
