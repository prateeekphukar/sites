---
kit_id: "library-physical-copy-loan-interval-audit-room"
status: draft
review_date:
---
# Library Renewal Due Date Chain Audit Worksheet

> [!info] Review synthetic renewal attempt chronology and coherently recorded due-date transitions.

## Review context
- Synthetic scope/revision:
- Source limits:
- Cutoff (if declared):

### Expected
| requirement_id | attempt | revision | ordinal | requirement_ref |
|---|---|---|---|---|
| | | | | |

### Observed
| observation_id | attempt | revision | ordinal | state | prior_due | new_due | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### Review
| key | state | effective_due | evidence_refs |
|---|---|---|---|
| | | | |

known_required_count:  
assessed_count:  
held_count:  
unidentified_partial_rows:  
calculated_final_due:  
final_matches:  

## Verification gate
- [ ] Only synthetic library/copy/loan/revision, explicit local opening due date and reported final. No real patrons/book content, library policy, reminders, fines, actual renewal or communications. Expected attempt/revision exact key, unique admin/ref and positive contiguous ordinal. Known missing admin held denominator, partial missing key separate, all-null ignored; duplicate attempt/ordinal/admin/ref held.
- [ ] Independent observation type observation, unique observation ID/ref, same attempt/revision/ordinal, explicit approved/denied/pending, prior_due explicit. Approved requires new_due strictly later than prior; denied/pending requires new_due null explicitly. Wrong scope, duplicate/reused evidence, unknown state/type or missing prior held. Extra/unlinked separate.
- [ ] Process expected ordinal order: each prior_due must equal prior coherent effective due, opening first. Approved updates; denied/pending preserves; broken predecessor holds later chain, no guessed dates. Final only if full complete_chain affirmed, no unresolved/extra/partial, all expected coherent. Empty attempts preserve opening only if complete and no_renewals_affirmed true; contradictory no-renewals with attempts holds. Compare final to reported (boolean or null when held). No actual renewal or policy.

Unknowns / next evidence:
- 

## Links
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Home]]
