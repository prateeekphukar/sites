---
kit_id: "club-tied-trio-mini-table-audit-room"
status: draft
review_date:
---
# Club Tied Trio Mini Table Audit Worksheet

> [!info] Compute a fictional three-alias mini-table using explicitly stated synthetic 3/1/0 points, without ranking.

## Supplied synthetic fields
- scope_alias:
- teams:
- games:
- synthetic_rule:

## Review fields
- mini_table:
- matched_claim_count:
- claim_mismatch_count:

## Verification gate
- [ ] Fictional recreational non-gambling exact three distinct aliases each equal overall integer points0..10000. Explicit synthetic rule 3/1/0 only. Exactly three completed games with explicit orientation and scores0..10000; each unordered pair among three exactly once, no self/scope mismatch. No official decisions, ranking, real scores, betting or actions. Invalid/incomplete/duplicate pair held.
- [ ] Initialize per identity mini points, for and against zero. For each game add home_score to home for, away against; vice versa for away. Synthetic winner receives3 loser0; tie1 each. Difference for−against. Overall points only establish eligibility for tied trio; not added to mini points.
- [ ] Compare independently supplied claimed mini points and difference exact per alias. Report mini_table in supplied alias order, no automatic rank, tie resolution or advancement. Raw for not difference; wrong claimed difference held.

## Counterexample and positive check
- A>B3–0, B>C2–0, C>A1–0: All mini3; diffs A+2 B−1 C−1.
- Corrected claims diff2,-1,-1: All matched; no rank.
- Duplicate pair or unequal overall points: Hold inventory, not valid trio.
- Incomplete or out-of-range score: Invalid, no inferred result.

## Links
- [[Templates/Club Two Leg Swapped Side Aggregate Audit Worksheet|Club Two Leg Swapped Side Aggregate Audit Worksheet]]
- [[Templates/Club Shared Competition Rank Reconcile Worksheet|Club Shared Competition Rank Reconcile Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
