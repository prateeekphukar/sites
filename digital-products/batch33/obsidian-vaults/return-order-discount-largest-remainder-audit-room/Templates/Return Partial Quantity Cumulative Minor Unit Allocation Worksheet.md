---
kit_id: "return-order-discount-largest-remainder-audit-room"
status: draft
review_date:
---
# Return Partial Quantity Cumulative Minor Unit Allocation Worksheet

> [!info] Audit fictional cumulative proportional minor-unit allocation for exactly two chronological return records.

## Explicit fictional inputs
- scope_alias:
- original_net:
- original_quantity:
- events:

## Review fields
- first_expected:
- second_expected:
- cumulative_expected:
- unallocated_minor_units:
- first_delta:
- second_delta:
- claims_match:

## Verification gate
- [ ] Fictional original net N integer0..1e6, quantity Q integer1..1000, exactly two distinct event aliases with chronological order sequences 1 then2, each nonnegative whole quantity and explicit claim. Combined q1+q2≤Q, invalid/missing/duplicate/reversed order blocked; no actual refunds, taxes/accounting/eligibility or advice.
- [ ] First allocation=floor(N*q1/Q). Cumulative allocation=floor(N*(q1+q2)/Q). Second= cumulative−first (residual-aware, not floor of q2 alone). Unallocated=N−cumulative. Explicit zero allowed, no inferred amount. Sum first+second=cumulative, if all returned exactly N.
- [ ] Compare claims separately using expected−claimed signed delta; correct total alone insufficient, and individually floored q2 may underallocate. Return integer diagnostic only, never issue refunds.

## Counterexamples
- N100/Q3 q1=1 q2=2: First33 second67, cumulative100, not33+66.
- Correct claims33+67: Both exact.
- q1+q2<Q: Cumulative floor and remainder retained.
- Combined exceeds Q, duplicate aliases, unknown qty: Blocked; no cap or invented event.

## Links
- [[Templates/Return Order Discount Largest Remainder Audit Worksheet|Return Order Discount Largest Remainder Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
