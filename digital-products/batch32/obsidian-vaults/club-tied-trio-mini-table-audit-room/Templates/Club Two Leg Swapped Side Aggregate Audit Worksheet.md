---
kit_id: "club-tied-trio-mini-table-audit-room"
status: draft
review_date:
---
# Club Two Leg Swapped Side Aggregate Audit Worksheet

> [!info] Review synthetic recreational two-leg identity aggregation, without actual results or tie rules.

## Supplied synthetic fields
- scope_alias:
- participant_a:
- participant_b:
- legs:
- claimed_a_total:
- claimed_b_total:

## Review fields
- a_total:
- b_total:
- a_claim_delta:
- b_claim_delta:
- claims_match:
- aggregate_tied:
- unresolved_tie:

## Verification gate
- [ ] Fictional recreational non-gambling only, two distinct participant aliases, exactly two completed synthetic games with scores whole 0..10000 and explicit swapped orientation: first A home/B away, then B home/A away. No actual scores, rankings, official decisions, wagering or actions. Invalid/missing game, aliases, completion or orientation held, no first/second side assumption.
- [ ] Aggregate score by participant identity: A=leg1 home+leg2 away; B=leg1 away+leg2 home. Compare claimed identity totals exactly (calculated−claimed signed delta). Never add home/home across swapped fixtures. Tied aggregate explicitly unresolved regardless claim correctness; no invented away-score or other tiebreak.
- [ ] Return calculated totals, claim deltas, claims_match and tie flags. Valid arithmetic with non-tie and exact claims qualifies; tie unresolved, not official winner or result. No actual scoring or advancement.

## Counterexample and positive check
- A1 B2 then B0 A3: A4 B2; home totals1/5 wrong, held.
- Same legs claimed4/2: Exact claims, passes arithmetic.
- A1 B0 then B1 A0: 1/1 tie unresolved, never decide.
- Missing/incomplete leg or same orientation twice: Held or invalid; no inferred swapped identity.

## Links
- [[Templates/Club Tied Trio Mini Table Audit Worksheet|Club Tied Trio Mini Table Audit Worksheet]]
- [[Templates/Club Shared Competition Rank Reconcile Worksheet|Club Shared Competition Rank Reconcile Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
