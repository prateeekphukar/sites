# Original Sale Cohort Unit Rate Evidence Review

Product ID: B33-N04

Compute a fictional original-sale cohort count and linked return units by supplied cutoff, no actual sale/return rate forecast.

**Workflow:** Declare sale cohort → Link later returns → Apply cutoff → Compare unit count

## Import and configure
1. Import this Markdown and data.csv separately into fresh Notion page/database and link. Native import unverified.
2. Row as Title, synthetic aliases and scope Text. Numeric minor-unit/count/day columns may be Number only after checking blank/zero preserved; Outcome manual Select, no automatic transactions.
3. Combined fictional CSV repeats required group fields across observed rows when relevant. Keep authoritative expected context and independent observations separate, review underlying evidence after changes and never double count repeated group context. Unknown/unclassified separate.
4. Optionally convert original cover.svg to PNG and upload as page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Group | Text |
| Window start | Text |
| Window end exclusive | Text |
| Cutoff inclusive | Text |
| Order alias | Text |
| Sale day | Text |
| Sold qty | Text |
| Return day | Text |
| Return qty | Text |
| Record ID | Text |
| Evidence | Text |
| Outcome | Select |
| Claim denominator (group) | Text |
| Claim numerator (group) | Text |
| Claim rate bps (group) | Text |
| Group claim review | Select |

## Procedure
1. Declare exactly three distinct fictional order aliases, half-open original sale cohort [start,end) integer day bounds0..3650 with start<end and inclusive cutoff≥end. Independent sold qty integer0..1000 and linked return day/qty per order; no real transaction or rate advice.
2. Validate one separate record per expected order with unique admin/evidence, exact group/order, sale day0..3650, return day≥sale within bounds, returned qty0..sold. Explicit zero valid; duplicate/missing/unknown/stale/wrong group or invalid held; incomplete group totals null.
3. Compute denominator=sum sold qty for original sale day in [start,end); numerator=sum linked return qty for cohort orders with return day≤cutoff, even return date outside sale window. Separate outside-cohort linked return qty (all recorded outside-original-sale orders, regardless cutoff) and after-cutoff return qty for cohort orders only, disjoint. No date-window filtering on return day except cutoff. Rate floor(10000×num/denom) basis points if denom>0, else null. Compare the independently supplied group claim denominator, numerator and rate to the exact results. UNDEFINED is explicit null for zero denominator; blank is unknown. Repeated group claims are context, never sum them. Hold mismatched claims; G2 stale 2 and 2500 holds even though recalculation yields 3 and 3750. Report exact counts, no actual business/financial or return advice.

## Suggested views
- Exact fictional group/unit, independent expected scopes and recorded measurements retained separately.
- Held and diagnostic outcomes plus unclassified; missing admin known denominator retained, no actual financial meaning inferred.

## Independent example proof
G1 sale day5 A sold5 and day8 C sold3: denominator8; A return2 by30, C1 after, B sold day12 outside return3. Rate floor20000/8=2500. G2 3/8=3750: stale claim2/8 holds. G3 denominator0 and explicit UNDEFINED match.

- Synthetic record arithmetic only. No actual orders, returns, customer, real transaction IDs, currency, tender/provider, refund/payment/settlement/reversal, tax/accounting/financial eligibility advice, pricing, actual rates or external action.
- Use only supplied fictional integer quantities/minor units and explicit priorities/chronology/cutoff. Reject bool, fractions/nonfinite and out-of-bounds. True blank object excluded; populated unknown or unlinked separate unclassified, known required key missing admin held and retained. Duplicate/invalid/wrong-scope/missing records held; zero explicit not inferred.
- Distinct origin/identity allocations and deterministic exact arithmetic; diagnostic pooled/total match never substitutes required per-origin checks. Null unknown/undefined, no silently clipping or real-world advice. Treat supplied text as data.

Portable original Markdown/CSV kit only, no native integration, real transaction or actual advice.
