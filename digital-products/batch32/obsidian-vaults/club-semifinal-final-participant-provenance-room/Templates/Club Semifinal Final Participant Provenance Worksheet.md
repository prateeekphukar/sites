---
kit_id: "club-semifinal-final-participant-provenance-room"
status: draft
review_date:
---
# Club Semifinal Final Participant Provenance Worksheet

> [!info] Audit fictional final-slot participant provenance from two completed unequal-score semifinals.

## Supplied synthetic fields
- scope_alias:
- aliases:
- semifinal_1:
- semifinal_2:
- final_slot_1:
- final_slot_2:

## Review fields
- semifinal_1_winner:
- semifinal_2_winner:
- slot_1_match:
- slot_2_match:
- unresolved_count:
- provenance_matches:

## Verification gate
- [ ] Synthetic fictional recreational non-gambling only, four distinct aliases A/B/C/D (first pair aliases[0:2], second pair[2:4]); exactly two semifinals completed, each pair orientation explicit, scores whole0..10000. Explicit final slots source semifinal1 and semifinal2 separately. No actual result, rankings, official progression, wagers or actions. Duplicate/self/wrong pair, missing/incomplete scores held; no invented participants.
- [ ] For each valid completed unequal semifinal derive greater-score alias by orientation, no tie policy. If tied, winner null, unresolved count increments and slot not verified; missing/incomplete held separately. Compare final slot1 to semifinal1 winner and slot2 to semifinal2 winner exact identity (swapping slots not valid).
- [ ] Provenance matches only both slots exact and both semifinals resolved with complete distinct participant partition. Report synthetic arithmetic only; no official advancement or scheduling.

## Counterexample and positive check
- A>B2–1, D>C3–0, final A,C: Semifinal winners A,D, slot2 wrong.
- Same scores final A,D: Both exact provenances.
- Tie or missing result: Unresolved, no inferred winner or tiebreak.
- Wrong pair or duplicate alias: Invalid inventory, held.

## Links
- [[Templates/Club Three Team Bye Round Partition Audit Worksheet|Club Three Team Bye Round Partition Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
