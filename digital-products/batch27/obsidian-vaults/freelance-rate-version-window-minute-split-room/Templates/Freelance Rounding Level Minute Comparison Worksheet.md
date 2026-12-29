---
kit_id: "freelance-rate-version-window-minute-split-room"
status: draft
review_date:
---
# Freelance Rounding Level Minute Comparison Worksheet

> [!info] Compare per-session versus pooled ceiling arithmetic with explicit fictional rule and recorded minutes.

## Scope (explicit)
- group:
- client_alias:
- day_alias:
- policy_alias:
- increment:
- complete_inventory:

### sessions
| record_id | group | minutes | evidence | record_type |
|---|---|---|---|---|
| | | | | |

### rounding_observations
| record_id | group | policy_alias | rule | recorded_minutes | evidence | record_type |
|---|---|---|---|---|---|---|
| | | | | | | |

### Results
| key | state | exact_total | per_session_ceiling | pooled_ceiling | level_difference | recorded_minutes | recorded_rule | comparison_difference | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

known_group_count:  
coherent_calculation_count:  
matched_count:  
held_count:  
unidentified_partial_rows:  

## Verification gate
- [ ] Synthetic group/client/day/policy aliases and supplied integer increment1..60; explicit complete unique duration list, each record unique admin/evidence exact group, nonnegative integer minutes0..2880 inclusive, zero valid, null missing. Duplicate/stale/unknown type/extra/incomplete holds aggregate; all-null ignored; no actual time tracking or billing policy selection.
- [ ] Compute exact total sum, per-session ceiling=sum ceil(m/increment)×increment (m=0 ->0), pooled ceiling=ceil(total/increment)×increment, difference per-session−pooled. No preference or actual price, cash or invoice.
- [ ] If independent rounding_observation provided exact group/policy, unique evidence, explicit rule per_session or pooled and recorded minutes; compare selected calculated−recorded. Missing observation state unrecorded, don't assume rule. Unknown/conflicting/duplicate rule or recorded mismatch held; arithmetic separate if coherent. No recommendations or real work/billing.

## Counterexamples
- 7+7 at increment15: Exact14; separate30; pooled15; difference15.
- Explicit zero-minute session: Adds zero to both.
- Recorded pooled30: Held mismatch −15, not rule selection.
- Blank duration/incomplete/duplicate or invalid increment: Hold, no inferred rounding.

## Links
- [[Templates/Freelance Rate Version Window Minute Split Worksheet|Freelance Rate Version Window Minute Split Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
