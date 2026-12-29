# Synthetic Example

All records and simulated policies fabricated; not actual grades, outcomes or advice.

## Academic Explicit Late Step Deduction Reconcile

Scope: scenario=SCEN-A; revision=V1; policy_evidence=POL-A; complete_inventory=true

### grade_records
| record_id | scenario | revision | due | submitted | original_earned | maximum | grace | step_length | points_per_step | protective_floor | evidence | record_type |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | SCEN-A | V1 | 100 | 111 | 8 | 10 | 10 | 60 | 2 | 5 | ER1 | grade_record |
| R2 | SCEN-A | V1 | 100 | 110 | 8 | 10 | 10 | 60 | 2 | 5 | ER2 | grade_record |
| R3 | SCEN-A | V1 | 100 | 111 | 3 | 10 | 10 | 60 | 2 | 5 | ER3 | grade_record |

### adjusted_records
| observation_id | record_id | scenario | revision | reported_adjusted | evidence | record_type |
|---|---|---|---|---|---|---|
| O1 | R1 | SCEN-A | V1 | 6 | AR1 | adjusted |
| O2 | R2 | SCEN-A | V1 | 8 | AR2 | adjusted |
| O3 | R3 | SCEN-A | V1 | 5 | AR3 | adjusted |

### Expected review
| key | state | post_grace_delay | step_count | nominal_deduction | adjusted_points | actual_deduction | reported_adjusted | difference_points | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | matched_recorded | 1 | 1 | 2 | 6 | 2 | 6 | 0 | POL-A, ER1, AR1 |
| R2 | matched_recorded | 0 | 0 | 0 | 8 | 0 | 8 | 0 | POL-A, ER2, AR2 |
| R3 | held_adjusted_mismatch | 1 | 1 | 2 | 3 | 0 | 5 | -2 | POL-A, ER3, AR3 |

R1 delay1 step1 adjusted6; R2 grace boundary adjusted8; R3 below floor adjusted3 not5, discrepancy−2.
Metrics: known_record_count=3; coherent_calculation_count=3; matched_count=2; held_count=1; unidentified_partial_rows=0.

### Counterexamples
- Original8, delay11, grace10, step60, deduct2: Post-grace1; one step; adjusted6.
- Delay10 equals grace10: No deduction; adjusted8.
- Original3 below protective floor5: Cannot increase; adjusted3, reported5 held.
- Unknown policy, invalid interval/step or missing evidence: Hold no assumed deadline/deduction.

## Academic Repeat Credit Quality Point Reconcile

Scope: repeat_group=GROUP-A; revision=V1; authorized_earned_cap=3; complete_inventory=true; policy_evidence=POL-A

### attempts
| attempt_id | course_alias | group | revision | state | credits | attempt_evidence |
|---|---|---|---|---|---|---|
| ATT-A | COURSE-A | GROUP-A | V1 | completed | 3 | ER1 |
| ATT-B | COURSE-B | GROUP-A | V1 | completed | 3 | ER2 |

### inclusion_records
| observation_id | attempt_id | group | revision | include_quality | earned_credit | quality_points_per_credit | quality_receipt | earned_receipt | record_type |
|---|---|---|---|---|---|---|---|---|---|
| O1 | ATT-A | GROUP-A | V1 | YES | YES | 2 | QR1 | CR1 | inclusion |
| O2 | ATT-B | GROUP-A | V1 | YES | YES | 4 | QR2 | CR2 | inclusion |

### Expected review
| key | state | raw_attempted_credits | quality_numerator | quality_denominator | claimed_earned_credits | authorized_cap | earned_excess | verified_earned_credits | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|
| GROUP-A/V1 | held_credit_cap_excess | 6 | 18 | 6 | 6 | 3 | 3 | — | POL-A, ER1, ER2, QR1, CR1, QR2, CR2 |

Attempted6, included quality 3×2+3×4=18 /6; claimed earned6 cap3 excess3, verified earned null. Turn second earned NO =>3 verified with quality unchanged.
Metrics: known_attempt_count=2; assessed_count=2; quality_included_count=2; earned_claim_count=2; held_count=1; unidentified_partial_rows=0.

### Counterexamples
- Both 3 credits included quality2/4, both earn YES cap3: Raw6, numerator18 denominator6, claimed6 excess3, verified earned null.
- Turn second earned flag NO: Claimed3 and verified3, quality numerator18 denom6 unchanged.
- Withdrawn earned YES or included missing points: Hold complete totals; no threshold inference.
- Zero credits/points and denominator0: Explicit zero valid; ratio undefined; blank/unknown held.

## Related templates
- [[Templates/Academic Explicit Late Step Deduction Reconcile Worksheet|Academic Explicit Late Step Deduction Reconcile Worksheet]]
- [[Templates/Academic Repeat Credit Quality Point Reconcile Worksheet|Academic Repeat Credit Quality Point Reconcile Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
