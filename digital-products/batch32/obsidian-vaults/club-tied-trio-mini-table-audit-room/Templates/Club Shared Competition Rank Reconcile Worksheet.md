---
kit_id: "club-tied-trio-mini-table-audit-room"
status: draft
review_date:
---
# Club Shared Competition Rank Reconcile Worksheet

> [!info] Audit a fictional four-alias lexicographic shared-rank calculation, never official standings.

## Supplied synthetic fields
- scope_alias:
- teams:

## Review fields
- ranks:
- matched_claim_count:
- claim_mismatch_count:

## Verification gate
- [ ] Only fictional recreational alias records, exactly four distinct aliases, explicit integer points/for/against 0..10000 and claimed rank1..4. No actual scores, official standings/rankings, predictions or betting. Invalid/duplicate alias or missing values held; no tiebreak beyond supplied synthetic comparator.
- [ ] Derive difference=for−against. Lexicographic key (points,difference,for) higher wins strictly; rank=1+count of other rows strictly lexicographically higher. Identical keys share same rank; next rank skips occupied competition positions. Do not assign unique ordinal or break ties via alphabet/order.
- [ ] Compare claimed rank exact per alias; return results in input order, distinguish shared position and skipped rank. A/B both (8,5,10) rank1, C(8,5,9) rank3, D(7,14,15) rank4 despite larger diff. No real ranking claim or policy recommendation.

## Counterexample and positive check
- A,B8 10/5 C8 9/4 D7 15/1: Expected1,1,3,4 vs unique ordinal1,2,3,4 B wrong.
- Corrected1,1,3,4: All matched.
- All identical records: Every alias rank1; no ordinal assignment.
- Duplicate alias/rank outside1..4: Invalid, held.

## Links
- [[Templates/Club Tied Trio Mini Table Audit Worksheet|Club Tied Trio Mini Table Audit Worksheet]]
- [[Templates/Club Two Leg Swapped Side Aggregate Audit Worksheet|Club Two Leg Swapped Side Aggregate Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
