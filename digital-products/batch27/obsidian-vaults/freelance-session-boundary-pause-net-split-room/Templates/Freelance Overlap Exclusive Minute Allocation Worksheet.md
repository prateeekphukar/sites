---
kit_id: "freelance-session-boundary-pause-net-split-room"
status: draft
review_date:
---
# Freelance Overlap Exclusive Minute Allocation Worksheet

> [!info] Audit exclusive and contested portions of an explicit synthetic pair of project sessions.

## Scope (explicit)
- report_window_start:
- report_window_end:
- work_alias:
- complete_pair:

### sessions
| record_id | work_alias | project | start | end | evidence | record_type |
|---|---|---|---|---|---|---|
| | | | | | | |

### Results
| key | state | duration_a | duration_b | contested_minutes | exclusive_a | exclusive_b | union_minutes | evidence_refs |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

known_pair_count:  
assessed_count:  
held_count:  
unidentified_partial_rows:  

## Verification gate
- [ ] Synthetic work alias and bounded reporting window [start,end), integer 0..2880; exactly two complete independent recorded sessions, distinct project aliases, unique record IDs/evidence, exact work alias. Positive duration strictly inside window, half-open. Unknown type, duplicate, invalid/outside, same project or missing fields held pair, no arithmetic; partial unknown source separately, blank ignored. No surveillance, actual work or concurrent billing.
- [ ] Compute durations A and B, contested=max(0,min(endA,endB)−max(startA,startB)), exclusiveA=durationA−contested, exclusiveB=durationB−contested, union=exclusiveA+exclusiveB+contested. Touching interval has contested0. Unlike collision checker explicitly report exclusive amounts and ambiguous contested minutes, never allocate contested to either.
- [ ] Output one pair with conserved totals; held fields null absent complete evidence. No actual billing policy, payment or advice.

## Counterexamples
- [0,60), [30,90): Dur60 each, exclusive30 each, contested30, union90 not120.
- Touching [0,30),[30,60): Zero contested; positive exclusive each.
- Same project or outside window: Hold pair; no guessed allocation.
- Duplicate/missing admin/evidence or third interval: Hold pair, no silent drop.

## Links
- [[Templates/Freelance Session Boundary Pause Net Split Worksheet|Freelance Session Boundary Pause Net Split Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
