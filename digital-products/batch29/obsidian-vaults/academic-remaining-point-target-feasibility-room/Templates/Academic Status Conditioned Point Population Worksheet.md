---
kit_id: "academic-remaining-point-target-feasibility-room"
status: draft
review_date:
---
# Academic Status Conditioned Point Population Worksheet

> [!info] Review explicit status effects on synthetic current and hypothetical pending point populations.

## Explicit fictional scope
- group:
- revision:
- complete_inventory:

### assessments
| requirement_id | assessment | group | revision | maximum | requirement_ref |
|---|---|---|---|---|---|
| | | | | | |

### status_records
| observation_id | assessment | group | revision | state | earned | receipt | record_type |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Results
| key | state | current_earned | current_possible | pending_possible | excused_possible | final_min_earned | final_max_earned | final_possible | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

known_required_count:  
assessed_count:  
graded_count:  
missing_zero_count:  
excused_count:  
pending_count:  
held_count:  
unidentified_partial_rows:  

## Verification gates
- [ ] Synthetic group/revision complete explicit assessment inventory, each exact assessment key and unique admin/ref, positive integer max≤100000. Known key missing admin stays held denominator, partial separate, all-null ignored, duplicate key/ID/ref held. No real students, grades, school policy or advice.
- [ ] Independent status record exact assessment/group/revision, unique ID/receipt, type status, explicit state GRADED with integer 0≤earned≤max; MISSING_ZERO with explicitly earned0 only; EXCUSED requires null score; NOT_GRADED requires null pending score. Blank missing not inferred pending or zero. Duplicate/stale/unknown, wrong scope, extra/missing status, invalid evidence held. All required complete and correct, otherwise full totals null.
- [ ] Sum GRADED/MISSING_ZERO earned and maxima into current numerator/denominator; EXCUSED excludes both and report excused maximum separately; NOT_GRADED pending max separately. Current fraction earned/current possible (undefined if denom0). Final hypothetical denominator current possible+pending possible; min numerator current earned, max current earned+pending possible using supplied maxima only. Undefined ratio when denominator zero, no actual grade prediction or decisions. Explicit counts by each state.

## Counterexamples
- 8/10 graded,0/10 missing,10 excused,10 not graded: Current8/20, final min8/30 max18/30.
- Change missing-zero to excused with null: Current8/10, final denominator20.
- Zero graded vs missing-zero: Both count if explicitly classified; missing unknown held.
- Excused/NOT_GRADED with nonnull score or duplicate status: Hold totals; no implicit classification.

## Links
- [[Templates/Academic Remaining Point Target Feasibility Worksheet|Academic Remaining Point Target Feasibility Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
