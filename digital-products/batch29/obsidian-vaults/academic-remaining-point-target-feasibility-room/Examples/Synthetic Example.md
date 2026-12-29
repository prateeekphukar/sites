# Synthetic Example

All records and simulated policies fabricated; not actual grades, outcomes or advice.

## Academic Remaining Point Target Feasibility

Scope: scenario=SCEN-A; revision=V1; complete_input=true

### scenario_records
| record_id | scenario | revision | current_earned | current_possible | remaining_max | target_bps | policy_evidence | record_evidence | record_type |
|---|---|---|---|---|---|---|---|---|---|
| R1 | SCEN-A | V1 | 73 | 100 | 20 | 8000 | PR1 | ER1 | scenario |
| R2 | SCEN-A | V1 | 73 | 100 | 20 | 7750 | PR2 | ER2 | scenario |
| R3 | SCEN-A | V1 | 95 | 100 | 0 | 9000 | PR3 | ER3 | scenario |

### Expected review
| key | state | final_possible | threshold_earned | minimum_required_remaining | minimum_attainable_earned | maximum_attainable_earned | remaining_max | evidence_refs |
|---|---|---|---|---|---|---|---|---|
| R1 | impossible_recorded | 120 | 96 | 23 | 73 | 93 | 20 | PR1, ER1 |
| R2 | feasible_recorded | 120 | 93 | 20 | 73 | 93 | 20 | PR2, ER2 |
| R3 | already_safe_no_remaining | 100 | 90 | 0 | 95 | 95 | 0 | PR3, ER3 |

73/100+20 at80%=need23 impossible; at77.5%=need20 feasible; 95/100+0 at90% already safe.
Metrics: known_scenario_count=3; assessed_count=3; feasible_count=1; impossible_count=1; already_safe_count=1; held_count=0; unidentified_partial_rows=0.

### Counterexamples
- 73/100 plus remaining20, target8000: Threshold96, need23>20 impossible.
- Same target7750: Threshold93, need20 exactly feasible.
- Already above target with zero remaining: Need0, explicit already_safe_no_remaining.
- Zero current denominator with future max positive, invalid total zero/missing: Compute only positive final denom; missing/invalid held.

## Academic Status Conditioned Point Population

Scope: group=GROUP-A; revision=V1; complete_inventory=true

### assessments
| requirement_id | assessment | group | revision | maximum | requirement_ref |
|---|---|---|---|---|---|
| R1 | A1 | GROUP-A | V1 | 10 | QR1 |
| R2 | A2 | GROUP-A | V1 | 10 | QR2 |
| R3 | A3 | GROUP-A | V1 | 10 | QR3 |
| R4 | A4 | GROUP-A | V1 | 10 | QR4 |

### status_records
| observation_id | assessment | group | revision | state | earned | receipt | record_type |
|---|---|---|---|---|---|---|---|
| O1 | A1 | GROUP-A | V1 | GRADED | 8 | ER1 | status |
| O2 | A2 | GROUP-A | V1 | MISSING_ZERO | 0 | ER2 | status |
| O3 | A3 | GROUP-A | V1 | EXCUSED | — | ER3 | status |
| O4 | A4 | GROUP-A | V1 | NOT_GRADED | — | ER4 | status |

### Expected review
| key | state | current_earned | current_possible | pending_possible | excused_possible | final_min_earned | final_max_earned | final_possible | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|
| GROUP-A/V1 | population_recorded | 8 | 20 | 10 | 10 | 8 | 18 | 30 | ER1, ER2, ER3, ER4 |

Current8/20; excused max10 separate; pending10; final min8/30 max18/30. Changing missing-zero to excused gives8/10 and final denominator20.
Metrics: known_required_count=4; assessed_count=4; graded_count=1; missing_zero_count=1; excused_count=1; pending_count=1; held_count=0; unidentified_partial_rows=0.

### Counterexamples
- 8/10 graded,0/10 missing,10 excused,10 not graded: Current8/20, final min8/30 max18/30.
- Change missing-zero to excused with null: Current8/10, final denominator20.
- Zero graded vs missing-zero: Both count if explicitly classified; missing unknown held.
- Excused/NOT_GRADED with nonnull score or duplicate status: Hold totals; no implicit classification.

## Related templates
- [[Templates/Academic Remaining Point Target Feasibility Worksheet|Academic Remaining Point Target Feasibility Worksheet]]
- [[Templates/Academic Status Conditioned Point Population Worksheet|Academic Status Conditioned Point Population Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
