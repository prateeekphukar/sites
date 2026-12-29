---
kit_id: "return-order-discount-largest-remainder-audit-room"
status: draft
review_date:
---
# Return Order Discount Largest Remainder Audit Worksheet

> [!info] Audit three fictional line-discount shares using explicit integer largest-remainder allocation.

## Explicit fictional inputs
- scope_alias:
- discount:
- lines:

## Review fields
- gross_total:
- allocated_discount_total:
- net_total:
- remaining_after_floors:
- lines:
- claims_match:

## Verification gate
- [ ] Exactly three distinct synthetic line aliases, whole gross minor units0..1e6, sum gross>0, explicit discount0..sum, priority permutation1,2,3 and nonnegative claimed line discount integers. No actual payment, refund, tax, eligibility, accounting or recommendation. Reject missing/malformed/duplicate aliases/priority, invalid discount; no inferred zero.
- [ ] For each line base=floor(D*gross/sum), integer remainder=(D*gross) mod sum. leftover D−sum bases; allocate exactly one extra unit to highest remainder lines in descending remainder, ascending priority for ties, until leftover exhausted. Use integer arithmetic, no floating rounding. Sum shares exactly D, line net=gross−share, net total=sum gross−D.
- [ ] Compare each expected share independent of claimed total: signed delta expected−claimed. All exact claims required; claim-shares summing D insufficient. No actual discount or refund action.

## Counterexamples
- Three gross100 each, D2 and priorities1,2,3: Expected1,1,0; claimed0,1,1 sums2 but wrong.
- 100/200/300 D7: Base1,2,3, remainder100/200/300, extra to C, 1,2,4.
- Zero gross one line and positive overall: Zero share on that line; no divide by zero.
- Duplicate priority or discount exceeds total: Blocked, no improvised tie rule.

## Links
- [[Templates/Return Partial Quantity Cumulative Minor Unit Allocation Worksheet|Return Partial Quantity Cumulative Minor Unit Allocation Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
