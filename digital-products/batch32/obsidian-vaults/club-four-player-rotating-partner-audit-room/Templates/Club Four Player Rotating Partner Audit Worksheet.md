---
kit_id: "club-four-player-rotating-partner-audit-room"
status: draft
review_date:
---
# Club Four Player Rotating Partner Audit Worksheet

> [!info] Review fictional 4-player, 3-round partner partition and unordered partner/opponent pair coverage.

## Supplied synthetic fields
- scope_alias:
- aliases:
- rounds:

## Review fields
- round_results:
- valid_partition_count:
- partner_pair_counts:
- opponent_pair_counts:
- missing_partner_pairs:
- repeated_partner_pairs:
- missing_or_under_opponent_pairs:
- repeated_or_over_opponent_pairs:
- rotation_complete:

## Verification gate
- [ ] Four distinct recreational fictional aliases, exactly three unique round IDs, each two unordered partner pairs of two distinct aliases. No actual people, scheduling, scores, rankings, official decisions, betting or actions. Verify each pair uses known aliases and round partitions all four exactly once (no duplicated player or missing). Invalid partition held; do not infer replacement.
- [ ] For each valid round, two unordered partner pairs increment partner count; cross-product pair_one×pair_two gives four unordered opponent pairs increments. Canonical pair sorted lexicographically only for grouping; no participant ranking. Enumerate all six theoretical pairs across four aliases. Invalid rounds excluded from counts and hold globally, no fabricated opponents.
- [ ] Pass only all three partitions valid, each of six partner pairs exactly1 and each opponent pair exactly2. Report all pair counts, missing partner count=0 list, repeated >1, under-opponent <2 and over >2 lists. Each round partition can pass alone yet repeated pair rotation fails. No actual allocation.

## Counterexample and positive check
- AB/CD AC/BD AB/CD: Partitions all valid but AB/CD twice, AD/BC missing; opponent AB/CD1, AD/BC3.
- AB/CD AC/BD AD/BC: All six partnerships once and opponents twice.
- Round repeats one player: Invalid partition, excluded arithmetic and held.
- Unknown or duplicate round ID: Held, never infer schedule.

## Links
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
