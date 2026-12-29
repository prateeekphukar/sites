---
kit_id: "music-practice-tempo-condition-evidence-room"
template_type: "music-recital-running-order-duration-audit-worksheet"
status: draft
review_date:
tags:
  - template/music-practice-tempo-condition-evidence-room
---
# Music Recital Running Order Duration Audit Worksheet

> [!info] Compare abstract slot sequence and recorded time totals for a declared version, without music content.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
### Planned Slots
| slot_id | slot | revision | position | duration_s | transition_s | plan_ref |
|---|---|---|---|---|---|---|
| | | | | | | |

### Observed Slots
| observation_id | slot | revision | position | duration_s | transition_s | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Results
| key | state | planned_total_s | observed_total_s | difference_s | evidence_refs |
|---|---|---|---|---|---|
| | | | | | |

## Verification gate
- [ ] 1. Synthetic generic slot aliases and seconds only; no music, song names, pitches, lyrics, rhythms, notation, audio, schedules or publishing action. Expected revision exact and window optional nonnegative seconds.
- [ ] 2. Unique known planned slot/revision key, positive integer sequence positions contiguous 1..N, explicit nonnegative duration and transition seconds (zero valid, null missing). Unique plan ID/ref, duplicate slot/position/ref holds affected scope. Known key missing admin retained; unknown logical key partial separate; all-null ignored.
- [ ] 3. Independently observed slot with unique observation ID/ref, exact revision/key and same position, explicit seconds, record type observation. Repeated/missing/extra/conflicting slot, stale revision or unknown type held; unknown/unlinked observations unresolved and suppress aggregate. No timing estimate for missing slot. Individually comparable when matching unique planned and observed slot and sequence position.
- [ ] 4. Per comparable slot total=duration+transition; difference observed−planned. Sum all planned/observed and difference only when all expected slots comparable, valid contiguous sequence, no extra or unidentified records; otherwise null whole totals even if some rows comparable. If whole observed complete and window supplied, remaining=window−observed (signed), else null. No actual event timing or scheduling claim.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
