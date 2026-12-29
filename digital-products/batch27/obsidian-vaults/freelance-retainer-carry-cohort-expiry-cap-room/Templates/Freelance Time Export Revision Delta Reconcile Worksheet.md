---
kit_id: "freelance-retainer-carry-cohort-expiry-cap-room"
status: draft
review_date:
---
# Freelance Time Export Revision Delta Reconcile Worksheet

> [!info] Compare original synthetic revision quantity to replacement segments and signed adjustment record.

## Scope (explicit)
- time_record:
- project:
- old_revision:
- current_revision:
- original_minutes:
- original_receipt:
- complete_segments:
- void_recorded:
- void_evidence:

### replacement_segments
| segment_id | time_record | project | revision | minutes | evidence | record_type |
|---|---|---|---|---|---|---|
| | | | | | | |

### adjustment_records
| adjustment_id | time_record | project | old_revision | current_revision | signed_minutes | evidence | record_type |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Results
| key | state | original_minutes | replacement_minutes | expected_delta | recorded_delta | delta_difference | evidence_refs |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

known_record_count:  
coherent_calculation_count:  
matched_count:  
held_count:  
unidentified_partial_rows:  

## Verification gate
- [ ] Synthetic stable time record/project and distinct explicit old/current revisions, original nonnegative integer minutes0..2880 and old receipt, complete_segments affirmation. No actual export, time tracking, invoices, financial adjustments or payroll. Unique replacement segment ID/evidence, exact current revision and alias/project, nonnegative integer minutes bounded; blank not zero, duplicate/wrong scope/unclassified held, all-null ignored.
- [ ] Replacement total=sum distinct new segments only; original never added. Require complete known segment inventory one or more records unless void_recorded true with explicit void evidence and zero segments; conflicting void and nonempty segments held. Explicit zero segment acceptable recorded; no replacement zero from absence. Sum bounded <=2880 or hold. Expected signed delta=new−old, negative reversal valid, zero unchanged valid.
- [ ] Independent adjustment exactly one unique ID/ref, exact alias/project+both revisions, explicitly signed integer minutes in -2880..2880. Compare expected delta−recorded signed minutes; missing/stale/duplicates/wrong sign held even linkage exact. Coherent calculated total and expected delta separately shown, no actual export/invoice/action.

## Counterexamples
- Original60, new20+35: Replacement55, expected delta−5, not +55 or 115.
- Recorded +55 despite exact linkage: Held adjustment mismatch −60.
- No segments with explicit void evidence: Replacement0, delta−original; absent affirmation held.
- Explicit equal totals delta0 vs absent adjustment: Zero valid if evidenced, missing held; duplicate/stale held.

## Links
- [[Templates/Freelance Retainer Carry Cohort Expiry Cap Worksheet|Freelance Retainer Carry Cohort Expiry Cap Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
