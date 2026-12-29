---
kit_id: "academic-drop-normalized-score-exclusion-audit-room"
status: draft
review_date:
---
# Academic Attempt Selection Cap Reconcile Worksheet

> [!info] Audit explicitly supplied fictional attempt selection and cap arithmetic.

## Explicit fictional scope
- assessment:
- revision:
- selection_rule:
- cap_bps:
- complete_attempts:

### attempts
| attempt_id | assessment | revision | sequence | state | earned | maximum | evidence | record_type |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### recorded_selection
| record_id | assessment | revision | selected_attempt | reported_capped_bps | receipt | record_type |
|---|---|---|---|---|---|---|
| | | | | | | |

### Results
| key | state | selected_attempt | selected_earned | selected_maximum | raw_normalized_bps | capped_bps | recorded_attempt | recorded_capped_bps | difference_bps | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | |

known_assessment_count:  
graded_attempt_count:  
pending_attempt_count:  
coherent_calculation_count:  
matched_count:  
held_count:  
unidentified_partial_rows:  

## Verification gates
- [ ] Fictional assessment/revision and complete explicit attempt inventory, explicit rule LATEST_GRADED or HIGHEST_NORMALIZED, integer cap0..10000 bps. No actual students/LMS semantics, policy recommendation or grading. Every attempt unique ID/evidence, positive unique sequence; exact scope, type attempt, explicit state GRADED or PENDING. GRADED whole 0≤earned≤positive max≤100000; PENDING earned/max both explicitly null, not zero or eligible. Missing/duplicate/stale/unknown/invalid held; blank ignored; at least one graded needed.
- [ ] LATEST_GRADED choose highest sequence among graded only; HIGHEST_NORMALIZED compare exact rational cross products earned1*max2, tie highest sequence. Select first, then floor exact normalized fraction×10000 to whole bps, cap min(cap,raw_bps); do not choose by rounded values or capped result. Preserve selected exact fraction.
- [ ] Independent recorded selection exact assessment/revision, unique receipt/admin, selected alias and reported cap bps explicit. Match only both alias and reported capped exact (difference selected calculated−recorded); wrong alias held even equal output. Missing or stale/duplicate held; complete arithmetic separately shown. No grade decision.

## Counterexamples
- Older80/100, newer7/10, pending3, cap7500: Highest selects older, cap7500.
- Same attempts latest rule: Latest graded selects newer,7000, pending ignored.
- Wrong recorded alias with equal cap: Hold even difference0.
- Duplicate sequence or pending with score: Hold; no inferred attempt.

## Links
- [[Templates/Academic Drop Normalized Score Exclusion Audit Worksheet|Academic Drop Normalized Score Exclusion Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
