---
kit_id: "academic-explicit-late-step-deduction-reconcile-room"
status: draft
review_date:
---
# Academic Repeat Credit Quality Point Reconcile Worksheet

> [!info] Separate fictional attempted credit, independently included quality points and claimed earned credit under explicit group cap.

## Explicit fictional scope
- repeat_group:
- revision:
- authorized_earned_cap:
- complete_inventory:
- policy_evidence:

### attempts
| attempt_id | course_alias | group | revision | state | credits | attempt_evidence |
|---|---|---|---|---|---|---|
| | | | | | | |

### inclusion_records
| observation_id | attempt_id | group | revision | include_quality | earned_credit | quality_points_per_credit | quality_receipt | earned_receipt | record_type |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

### Results
| key | state | raw_attempted_credits | quality_numerator | quality_denominator | claimed_earned_credits | authorized_cap | earned_excess | verified_earned_credits | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

known_attempt_count:  
assessed_count:  
quality_included_count:  
earned_claim_count:  
held_count:  
unidentified_partial_rows:  

## Verification gates
- [ ] Synthetic repeat group/revision, explicit complete inventory, authorized unique-group earned-credit cap integer 0..100 or explicitly bounded group total, supplied policy reference. Distinct attempted course aliases and attempt IDs, exact group/revision, completed/withdrawn, explicit integer credits0..100, unique attempt evidence. No official GPA, degree/credit decisions, actual students, enrollment or school policy. Missing admin retained known denominator; duplicate/unknown/partial held; blank ignored.
- [ ] Separate independent inclusion record exact attempt/group/revision with unique admin and distinct explicit quality_receipt and earned_receipt, include_quality YES/NO and earned_credit YES/NO. Quality points per credit explicit bounded integer0..10000 when included; null allowed only excluded/withdrawn. Earned YES and quality YES only completed; withdrawn must not earn or include. No assumed pass threshold or selecting attempt. Missing/duplicate/stale/unknown/wrong scope held; incomplete totals null.
- [ ] Coherent complete only: raw attempted credits sum all declared attempts; quality numerator=sum credits×points for include_quality YES, denominator=sum credits included; ratio undefined denom0, never official GPA. Claimed earned=sum credits where earned YES, compare cap; excess=max(0,claimed−cap); if claimed>cap hold verified_earned null (not clipped), keep coherent quality/raw/claimed arithmetic. If cap respected verified earned=claimed. Independent flags separate; no actual eligibility decisions.

## Counterexamples
- Both 3 credits included quality2/4, both earn YES cap3: Raw6, numerator18 denominator6, claimed6 excess3, verified earned null.
- Turn second earned flag NO: Claimed3 and verified3, quality numerator18 denom6 unchanged.
- Withdrawn earned YES or included missing points: Hold complete totals; no threshold inference.
- Zero credits/points and denominator0: Explicit zero valid; ratio undefined; blank/unknown held.

## Links
- [[Templates/Academic Explicit Late Step Deduction Reconcile Worksheet|Academic Explicit Late Step Deduction Reconcile Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
