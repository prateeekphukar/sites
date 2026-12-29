# Synthetic Example

All work records and policies fabricated; no actual billed time or payment claims.

## Freelance Retainer Carry Cohort Expiry Cap

Scope: period=PERIOD-A; cutoff_day=100; carry_cap=60; fresh_minutes=60; policy_receipt=POL1; complete_cohorts=true

### carry_cohorts
| cohort_id | period | priority | remainder_minutes | expiry_day | evidence | record_type |
|---|---|---|---|---|---|---|
| C-A | PERIOD-A | 1 | 40 | 100 | ER1 | cohort |
| C-B | PERIOD-A | 2 | 40 | 120 | ER2 | cohort |

### usage_records
| record_id | period | usage_minutes | evidence | record_type |
|---|---|---|---|---|
| U1 | PERIOD-A | 90 | UE1 | usage |

### Expected review
| key | state | raw_remainder | expired_minutes | eligible_minutes | cap_excluded_minutes | accepted_carry | carry_used | carry_remaining | fresh_used | fresh_remaining | overage_minutes | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PERIOD-A | reconciled_recorded | 80 | 40 | 40 | 0 | 40 | 40 | 0 | 50 | 10 | 0 | POL1, ER1, ER2, UE1 |

Raw80; expired40; eligible/accepted40; carry used40; fresh used50, remaining10; overage0. Both unexpired cap60 yields fresh remaining30.
Metrics: known_scenario_count=1; assessed_count=1; held_count=0; unidentified_partial_rows=0.

### Cohort conservation
| cohort | expired | eligible | cap_excluded | accepted | used | remaining |
|---|---|---|---|---|---|---|
| C-A | 40 | 0 | 0 | 0 | 0 | 0 |
| C-B | 0 | 40 | 0 | 40 | 40 | 0 |

### Counterexamples
- 40 expiry day100, 40 expiry120, cutoff100, cap60 fresh60 usage90: 40 expired, carry40 used; fresh50, 10 remaining.
- Both cohorts unexpired, cap60, same raw/count: Accepted40+20; cap-excluded20; carry60 used, fresh30, fresh remaining30, different result.
- Duplicate priority, missing expiry/evidence or unknown policy: Hold, never assume FIFO.
- Zero carry/fresh/usage explicit vs omitted: Zero valid; missing held; overage arithmetic when usage exceeds available.

## Freelance Time Export Revision Delta Reconcile

Scope: time_record=TIME-A; project=PROJ-A; old_revision=V1; current_revision=V2; original_minutes=60; original_receipt=OLD1; complete_segments=true; void_recorded=false; void_evidence=undefined

### replacement_segments
| segment_id | time_record | project | revision | minutes | evidence | record_type |
|---|---|---|---|---|---|---|
| S1 | TIME-A | PROJ-A | V2 | 20 | ER1 | segment |
| S2 | TIME-A | PROJ-A | V2 | 35 | ER2 | segment |
| — | — | — | — | — | — | — |

### adjustment_records
| adjustment_id | time_record | project | old_revision | current_revision | signed_minutes | evidence | record_type |
|---|---|---|---|---|---|---|---|
| A1 | TIME-A | PROJ-A | V1 | V2 | 55 | AE1 | adjustment |

### Expected review
| key | state | original_minutes | replacement_minutes | expected_delta | recorded_delta | delta_difference | evidence_refs |
|---|---|---|---|---|---|---|---|
| TIME-A | held_adjustment_mismatch | 60 | 55 | -5 | 55 | -60 | OLD1, ER1, ER2, AE1 |

Original60, replacement20+35=55, expected −5, recorded +55 mismatch −60; no actual action.
Metrics: known_record_count=1; coherent_calculation_count=1; matched_count=0; held_count=1; unidentified_partial_rows=0.

### Counterexamples
- Original60, new20+35: Replacement55, expected delta−5, not +55 or 115.
- Recorded +55 despite exact linkage: Held adjustment mismatch −60.
- No segments with explicit void evidence: Replacement0, delta−original; absent affirmation held.
- Explicit equal totals delta0 vs absent adjustment: Zero valid if evidenced, missing held; duplicate/stale held.

## Related templates
- [[Templates/Freelance Retainer Carry Cohort Expiry Cap Worksheet|Freelance Retainer Carry Cohort Expiry Cap Worksheet]]
- [[Templates/Freelance Time Export Revision Delta Reconcile Worksheet|Freelance Time Export Revision Delta Reconcile Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
