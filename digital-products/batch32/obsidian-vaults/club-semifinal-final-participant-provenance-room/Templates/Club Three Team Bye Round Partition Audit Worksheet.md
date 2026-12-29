---
kit_id: "club-semifinal-final-participant-provenance-room"
status: draft
review_date:
---
# Club Three Team Bye Round Partition Audit Worksheet

> [!info] Check a fictional three-alias round inventory for exact played/bye partition, no scores.

## Supplied synthetic fields
- scope_alias:
- aliases:
- rounds:

## Review fields
- round_results:
- valid_partition_count:
- missing_played_pairs:
- repeated_played_pairs:
- missing_byes:
- repeated_byes:
- partition_complete:

## Verification gate
- [ ] Three distinct fictional recreational aliases, exactly three unique round IDs, each explicitly two distinct played aliases plus one bye alias, all known aliases. No scores/results, real event scheduling, wagering or official decisions. Invalid unknown/self/missing/duplicate round held; no inferred bye.
- [ ] For each round partition valid iff played set size2 and bye is third distinct known alias, union exactly all three. Compute played unordered pair from valid distinct known played list independent of bye diagnostic. Count each pair among three required exactly once; list missing/repeated pair. Count explicit bye alias across rounds, report missing/repeated. Invalid partition can coexist with all played pairs count once; don't repair by guessing bye.
- [ ] Pass only all three partitions valid, each unordered played pair once and each alias bye once. Report diagnostics; no actual schedules or recommendations.

## Counterexample and positive check
- AB bye B, AC bye B, BC bye A: First partition invalid, all played pairs once, B bye repeated, C bye missing.
- AB bye C, AC bye B, BC bye A: All valid partitions, each pair/bye exactly once.
- Repeat AB played: Missing/repeated pair, held.
- Unknown alias or duplicate round: Held, no inferred schedule.

## Links
- [[Templates/Club Semifinal Final Participant Provenance Worksheet|Club Semifinal Final Participant Provenance Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
