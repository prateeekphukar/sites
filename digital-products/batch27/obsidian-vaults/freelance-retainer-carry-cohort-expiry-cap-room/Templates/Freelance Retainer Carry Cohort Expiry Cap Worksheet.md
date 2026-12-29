---
kit_id: "freelance-retainer-carry-cohort-expiry-cap-room"
status: draft
review_date:
---
# Freelance Retainer Carry Cohort Expiry Cap Worksheet

> [!info] Review synthetic minute cohorts with explicit expiry, cap and supplied priority consumption order.

## Scope (explicit)
- period:
- cutoff_day:
- carry_cap:
- fresh_minutes:
- policy_receipt:
- complete_cohorts:

### carry_cohorts
| cohort_id | period | priority | remainder_minutes | expiry_day | evidence | record_type |
|---|---|---|---|---|---|---|
| | | | | | | |

### usage_records
| record_id | period | usage_minutes | evidence | record_type |
|---|---|---|---|---|
| | | | | |

### Results
| key | state | raw_remainder | expired_minutes | eligible_minutes | cap_excluded_minutes | accepted_carry | carry_used | carry_remaining | fresh_used | fresh_remaining | overage_minutes | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | |


### Cohort detail
| cohort | expired | eligible | cap_excluded | accepted | used | remaining |
|---|---|---|---|---|---|---|
| | | | | | | |

known_scenario_count:  
assessed_count:  
held_count:  
unidentified_partial_rows:  

## Verification gate
- [ ] Fictional explicit period/cutoff day0..3650, nonnegative integer minutes0..2880, eligible carry cap/fresh minutes, supplied policy receipt and complete cohort inventory. Each cohort unique alias/admin evidence and unique positive priority; expiry day explicit 0..3650, remainder nonnegative; expiry<=cutoff expires at start of that day. No implicit FIFO, user provides priority and policy; no actual contract/payroll/rates.
- [ ] Sort by supplied ascending numeric priority. Per cohort expired=remainder when expiry<=cutoff else zero; eligible=remainder−expired. Starting cap remaining carry_cap, accept min(eligible,max cap remaining), cap excluded=eligible−accepted; subtract accepted from cap. Explicit unique usage row correct period, nonnegative minutes/evidence; unknown/duplicate/missing/wrong scope held entire, no guesses. Blank all null ignored only outside scope.
- [ ] Consume accepted carry in same priority order before fresh per policy receipt: used_i=min(accepted_i,remaining_usage); subtract; cohort remaining=accepted−used. Fresh used=min(fresh_minutes,residual usage), fresh remaining=fresh−used, overage=residual−fresh used. Report per cohort and totals; conservation raw=expired+eligible; eligible=cap_excluded+accepted; accepted=carry_used+carry_remaining; usage=carry_used+fresh_used+overage. Held all arithmetic null, preserve supplied known scope. No actual contractual/financial advice.

## Counterexamples
- 40 expiry day100, 40 expiry120, cutoff100, cap60 fresh60 usage90: 40 expired, carry40 used; fresh50, 10 remaining.
- Both cohorts unexpired, cap60, same raw/count: Accepted40+20; cap-excluded20; carry60 used, fresh30, fresh remaining30, different result.
- Duplicate priority, missing expiry/evidence or unknown policy: Hold, never assume FIFO.
- Zero carry/fresh/usage explicit vs omitted: Zero valid; missing held; overage arithmetic when usage exceeds available.

## Links
- [[Templates/Freelance Time Export Revision Delta Reconcile Worksheet|Freelance Time Export Revision Delta Reconcile Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
