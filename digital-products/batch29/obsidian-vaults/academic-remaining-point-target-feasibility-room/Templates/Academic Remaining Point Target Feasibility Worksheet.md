---
kit_id: "academic-remaining-point-target-feasibility-room"
status: draft
review_date:
---
# Academic Remaining Point Target Feasibility Worksheet

> [!info] Compute hypothetical bounded attainable numerator and minimum future whole points for an explicitly supplied target.

## Explicit fictional scope
- scenario:
- revision:
- complete_input:

### scenario_records
| record_id | scenario | revision | current_earned | current_possible | remaining_max | target_bps | policy_evidence | record_evidence | record_type |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

### Results
| key | state | final_possible | threshold_earned | minimum_required_remaining | minimum_attainable_earned | maximum_attainable_earned | remaining_max | evidence_refs |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

known_scenario_count:  
assessed_count:  
feasible_count:  
impossible_count:  
already_safe_count:  
held_count:  
unidentified_partial_rows:  

## Verification gates
- [ ] Invented hypothetical practice scenario/revision and explicit complete_input true. Unique scenario record IDs/policy and record evidence, exact scope. Each integer earned/possible/remaining maximum 0..100000, earned≤possible, final possible+remaining>0, target BPS integer0..10000. Null not zero; malformed/duplicate/unknown type or missing evidence held, partial separately, blank ignored. No actual students, grades, advising or predictions.
- [ ] Exact threshold numerator=ceil(target_bps×(current_possible+remaining_max)/10000) via integer ceil division, min required remaining=max(0,threshold−current_earned); min/max attainable numerators current_earned, current_earned+remaining_max over known final denominator. No assumed performance. If requirement zero, already_safe incl explicit remaining0; if requirement≤remaining and >0 feasible; if >remaining impossible, if remaining zero and unmet state impossible_no_remaining. Report exact fractions not predictions.
- [ ] One result per identifiable record; known missing admin held denominator; held arithmetic null, no inferred point/policy. No actual grade thresholds or choices recommended.

## Counterexamples
- 73/100 plus remaining20, target8000: Threshold96, need23>20 impossible.
- Same target7750: Threshold93, need20 exactly feasible.
- Already above target with zero remaining: Need0, explicit already_safe_no_remaining.
- Zero current denominator with future max positive, invalid total zero/missing: Compute only positive final denom; missing/invalid held.

## Links
- [[Templates/Academic Status Conditioned Point Population Worksheet|Academic Status Conditioned Point Population Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
