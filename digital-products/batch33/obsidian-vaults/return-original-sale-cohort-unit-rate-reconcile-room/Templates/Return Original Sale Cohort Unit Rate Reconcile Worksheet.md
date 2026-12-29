---
kit_id: "return-original-sale-cohort-unit-rate-reconcile-room"
status: draft
review_date:
---
# Return Original Sale Cohort Unit Rate Reconcile Worksheet

> [!info] Audit fictional original-sale cohort units with linked return events and supplied cutoff.

## Explicit fictional inputs
- scope_alias:
- window_start:
- window_end:
- cutoff:
- orders:
- recorded_claim (sold, returned, rate_bps; null rate only for zero denominator):

## Review fields
- cohort_sold_units:
- cohort_returned_units:
- cohort_rate_bps:
- outside_cohort_return_units:
- after_cutoff_cohort_return_units:
- cohort_order_count:
- claims_match:

## Verification gate
- [ ] Exactly three distinct fictional order aliases; sale day integer0..3650 and sold quantity0..1000, one linked return record per order explicit return day≥sale day within0..3650, return quantity0..sold. Declared original sale cohort half-open [start,end) with start<end and inclusive cutoff≥end, bounds0..3650. No actual orders/customer/payment details, eligibility, forecasts, accounting or tax advice. Invalid/missing/duplicate order or dates blocked.
- [ ] Cohort denominator=sum original sold units for orders whose sale day satisfies start≤sale<end. Numerator sum linked return units for those cohort orders when return_day≤cutoff inclusive even if return outside sale interval. All outside-original-cohort return units regardless of cutoff separate; after-cutoff returns of cohort orders separately, avoid double count. No using return-date selection as cohort.
- [ ] Rate integer floor(10000*num/denom) basis points, denominator0 -> null (not zero); report original cohort order count, excluded outside and delayed return quantities. Require separate recorded_claim sold, returned, rate_bps (explicit null only for zero denominator); compare all three, mismatch needs_information with claims_match=false. No real return rate recommendations or action.

## Counterexamples
- A sale5 qty5 ret25 qty2; B sale12 ret20 qty3; C sale8 qty3 ret40 qty1; window0–10 cutoff30: Denom8 num2 2500bps; outside3 after cutoff1.
- Cutoff40: C now included numerator3, 3750bps; outside3 unchanged.
- No cohort sold units: Denom0, rate null.
- Return before sale or qty>sold/duplicate alias: Blocked, no guessed eligibility.

## Links
- [[Templates/Return Cash Versus Noncash Recovery Reconcile Worksheet|Return Cash Versus Noncash Recovery Reconcile Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
