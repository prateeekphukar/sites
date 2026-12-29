---
kit_id: "quilt-binding-closed-loop-join-length-reconcile-room"
status: draft
review_date:
---
# Quilt Binding Closed Loop Join Length Reconcile Worksheet

> [!info] Compare abstract strip-length sum under closed-loop versus open join count arithmetic.

## Explicit synthetic fields
- scope_alias:
- revision:
- admin_id:
- evidence:
- unit:
- width:
- height:
- strip_count:
- strip_length:
- overlap:
- claimed_closed_net:
- claimed_perimeter:

## Review fields
- raw_strip_total:
- closed_join_count:
- open_join_count:
- closed_net:
- open_net_diagnostic:
- perimeter:
- closed_surplus:
- net_claim_delta:
- perimeter_claim_delta:
- claims_match:
- capacity_meets:

## Verification gate
- [ ] Synthetic abstract rectangle positive W/H mm≤1e6, strip count n1..1000, equal length positive mm≤1e6, explicit overlap nonnegative < strip length (including zero). Independent claimed closed net and perimeter, explicit unit/scope/revision/admin/evidence. No actual binding/cutting/assembly/material or purchasing instructions. Malformed/missing/duplicate held.
- [ ] Raw total=n×strip length. A closed loop has n joins in this declared arithmetic model (including one closing join), open chain n−1 joins diagnostic only. Closed net=raw−n×overlap; open diagnostic=raw−(n−1)×overlap. Required abstract perimeter=2(W+H). Signed surplus closed net−perimeter; short held. No real allowance or physical construction advice.
- [ ] Compare both independent claims (computed closed net and perimeter minus claim), all exact and closed capacity≥perimeter required. Open length cannot replace closed calculation even if both exceed perimeter. No actual material/cutting action.

## Counterexamples
- W300 H200 n5 length215 overlap15: Raw1075 closed1000 open1015 perimeter1000.
- Claim closed net1015: Held net−15 even capacity exact.
- Claim closed1000 perimeter1000: Exact both, capacity meets.
- Overlap≥length / count0 or missing claims: Invalid, no inferred join.

## Links
- [[Templates/Quilt Backing Panel Join Overlap Axis Audit Worksheet|Quilt Backing Panel Join Overlap Axis Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
