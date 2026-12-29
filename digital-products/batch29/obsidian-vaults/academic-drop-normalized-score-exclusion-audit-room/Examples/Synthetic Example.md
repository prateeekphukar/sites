# Synthetic Example

All records and simulated policies fabricated; not actual grades, outcomes or advice.

## Academic Drop Normalized Score Exclusion Audit

Scope: group=GROUP-A; revision=V1; rule=DROP_ONE_LOWEST_NORMALIZED; complete_inventory=true

### assessed_records
| record_id | group | revision | priority | earned | maximum | protected | evidence | record_type |
|---|---|---|---|---|---|---|---|---|
| REC-A | GROUP-A | V1 | 1 | 3 | 5 | false | ER1 | assessment |
| REC-B | GROUP-A | V1 | 2 | 40 | 100 | false | ER2 | assessment |

### recorded_exclusion
| observation_id | group | revision | excluded_record | receipt | record_type |
|---|---|---|---|---|---|
| O1 | GROUP-A | V1 | REC-A | RE1 | exclusion |

### Expected review
| key | state | selected_drop | recorded_drop | before_earned | before_possible | retained_earned | retained_possible | evidence_refs |
|---|---|---|---|---|---|---|---|---|
| GROUP-A/V1 | held_recorded_mismatch | REC-B | REC-A | 43 | 105 | 3 | 5 | ER1, ER2, RE1 |

3/5=60% vs 40/100=40%, drop REC-B; before43/105 retained3/5, recorded REC-A mismatch.
Metrics: known_group_count=1; coherent_calculation_count=1; matched_count=0; held_count=1; unidentified_partial_rows=0.

### Counterexamples
- 3/5 vs 40/100: 40/100 lower normalized, drop REC-B; raw min would incorrectly drop 3.
- Lowest protected: Select lowest eligible instead; protected never removed.
- Equal ratio tie: Lower unique priority wins; duplicate priority held.
- Recorded wrong alias or unknown/missing evidence: Held; no grade decision.

## Academic Attempt Selection Cap Reconcile

Scope: assessment=ASSESS-A; revision=V1; selection_rule=HIGHEST_NORMALIZED; cap_bps=7500; complete_attempts=true

### attempts
| attempt_id | assessment | revision | sequence | state | earned | maximum | evidence | record_type |
|---|---|---|---|---|---|---|---|---|
| ATT-A | ASSESS-A | V1 | 1 | GRADED | 80 | 100 | ER1 | attempt |
| ATT-B | ASSESS-A | V1 | 2 | GRADED | 7 | 10 | ER2 | attempt |
| ATT-C | ASSESS-A | V1 | 3 | PENDING | — | — | ER3 | attempt |

### recorded_selection
| record_id | assessment | revision | selected_attempt | reported_capped_bps | receipt | record_type |
|---|---|---|---|---|---|---|
| R1 | ASSESS-A | V1 | ATT-B | 7500 | RE1 | selection |

### Expected review
| key | state | selected_attempt | selected_earned | selected_maximum | raw_normalized_bps | capped_bps | recorded_attempt | recorded_capped_bps | difference_bps | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|---|
| ASSESS-A/V1 | held_recorded_selection_mismatch | ATT-A | 80 | 100 | 8000 | 7500 | ATT-B | 7500 | 0 | ER1, ER2, ER3, RE1 |

Highest exact ATT-A 80/100 ->8000 floor, cap7500. Recorded ATT-B but cap7500 mismatch alias despite difference0.
Metrics: known_assessment_count=1; graded_attempt_count=2; pending_attempt_count=1; coherent_calculation_count=1; matched_count=0; held_count=1; unidentified_partial_rows=0.

### Counterexamples
- Older80/100, newer7/10, pending3, cap7500: Highest selects older, cap7500.
- Same attempts latest rule: Latest graded selects newer,7000, pending ignored.
- Wrong recorded alias with equal cap: Hold even difference0.
- Duplicate sequence or pending with score: Hold; no inferred attempt.

## Related templates
- [[Templates/Academic Drop Normalized Score Exclusion Audit Worksheet|Academic Drop Normalized Score Exclusion Audit Worksheet]]
- [[Templates/Academic Attempt Selection Cap Reconcile Worksheet|Academic Attempt Selection Cap Reconcile Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
