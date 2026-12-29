---
kit_id: "floral-two-bunch-size-bounded-cover-claim-audit-room"
status: draft
review_date:
---
# Floral Two Bunch Size Bounded Cover Claim Audit Worksheet

> [!info] Audit hypothetical bounded integer pack-cover arithmetic under an explicitly fixed lexicographic objective, no buying advice.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- packs:
- demand:
- claimed_i:
- claimed_j:
- claimed_total:
- claimed_excess:
- claimed_feasible:

## Review fields
- i:
- j:
- total:
- excess:
- feasible:
- i_delta:
- j_delta:
- total_delta:
- excess_delta:
- feasible_matches:
- claims_match:

## Verification gate
- [ ] Synthetic exactly two distinct pack IDs with distinct evidence aliases, each positive integer size1..1000, cap0..6, explicit demand0..12000 and scope/revision/unit/admin/evidence. Independent claims i,j,total,excess and feasible boolean; nullable numeric claims only for claimed infeasible, require explicit null. Missing/duplicate/unknown metadata held. No purchasing, pricing, floral design or stock advice.
- [ ] Enumerate all integer i∈[0,capA], j∈[0,capB] (≤49 pairs). total=i*sizeA+j*sizeB; retain only total>=demand. Among candidates select lex smallest (total−demand, i+j, i) using provided input pack order; deterministic arithmetic only, not recommendation. For demand0 zero packs optimal. If none feasible return i/j/total/excess null, feasible false; no numeric solution or invented stock.
- [ ] Compare each independent claim exact, including null when infeasible; signed deltas only where both numeric. Exact claims AND feasible true required to mark arithmetic gate passes; truthful infeasible still held. No purchase/stock action.

## Counterexamples
- size8/11 caps3/3 D29: i1 j2 total30 excess1, not2/2 total38.
- D0: i0 j0 total0 excess0, feasible.
- D exceeds max cover: All numeric solution null, feasible false held even exact claim.
- Tie excess and pack count: Lowest i wins; no price/flower preference.

## Links
- [[Templates/Floral Loss Basis Grossup Versus Additive Audit Worksheet|Floral Loss Basis Grossup Versus Additive Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
