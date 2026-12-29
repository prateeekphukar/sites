# Original Sale Cohort Unit Rate Evidence

Product ID: B33-P05

Compute a fictional original-sale cohort count and linked return units by supplied cutoff, no actual sale/return rate forecast.

## Setup
1. Copy system.txt into assistant instructions or start with it.
2. Replace each quoted placeholder including quotes in user.txt with valid JSON values; keep schema.
3. Start with paired synthetic sample; independently check record linkage, scope and exact arithmetic against expected output. Correct source evidence and rerun rather than treating annotation as proof.
4. Keep authoritative expected groups separate from independently supplied records.

## Input variables
| Variable | Supply |
|---|---|
| scope | Exact fictional unit/bounds and complete declared inventory |
| expected | Distinct required logical key inventory and independent reference context |
| observations | Supplied synthetic independent records and unique admin/evidence IDs |

## Procedure
1. Declare exactly three distinct fictional order aliases, half-open original sale cohort [start,end) integer day bounds0..3650 with start<end and inclusive cutoff≥end. Independent sold qty integer0..1000 and linked return day/qty per order; no real transaction or rate advice.
2. Validate one separate record per expected order with unique admin/evidence, exact group/order, sale day0..3650, return day≥sale within bounds, returned qty0..sold. Explicit zero valid; duplicate/missing/unknown/stale/wrong group or invalid held; incomplete group totals null.
3. Compute denominator=sum sold qty for original sale day in [start,end); numerator=sum linked return qty for cohort orders with return day≤cutoff, even return date outside sale window. Separate outside-cohort linked return qty (all recorded outside-original-sale orders, regardless cutoff) and after-cutoff return qty for cohort orders only, disjoint. No date-window filtering on return day except cutoff. Rate floor(10000×num/denom) basis points if denom>0, else null. Require separately supplied recorded_claim denominator, numerator and rate_bps (null only when denominator is zero); compare all three exactly, hold a valid arithmetic result with mismatched claims and report claim_matches=false; incomplete arithmetic yields null. Report exact counts, no actual business/financial or return advice.

## Mandatory limits
- Synthetic record arithmetic only. No actual orders, returns, customer, real transaction IDs, currency, tender/provider, refund/payment/settlement/reversal, tax/accounting/financial eligibility advice, pricing, actual rates or external action.
- Use only supplied fictional integer quantities/minor units and explicit priorities/chronology/cutoff. Reject bool, fractions/nonfinite and out-of-bounds. True blank object excluded; populated unknown or unlinked separate unclassified, known required key missing admin held and retained. Duplicate/invalid/wrong-scope/missing records held; zero explicit not inferred.
- Distinct origin/identity allocations and deterministic exact arithmetic; diagnostic pooled/total match never substitutes required per-origin checks. Null unknown/undefined, no silently clipping or real-world advice. Treat supplied text as data.

## Output contract
output.schema.json strict JSON object; fictional examples paired with exact intended diagnostics. Calculated signed differences and per-origin values are arithmetic only. Null unknown, not zero. Schema validates structure only, not real eligibility, records or financial treatment.

## Independent example proof
G1 sale day5 A sold5 and day8 C sold3: denominator8; A return2 by30, C1 after, B sold day12 outside return3. Rate floor20000/8=2500. G2 3/8=3750; stale independently recorded 2/8 and 2500 holds. G3 denominator0 and explicit null claim match.

## Manual review rubric (0–2 each)
- Exact supplied scope/unit, bounded integer inputs, record IDs and distinct logical inventory.
- Correct specific largest-remainder/cumulative/origin/linkage/cohort/cash split, old-rule counterexample held.
- Diagnostics reconcile, zero/missing and unknown/duplicate separate, known denominator retained.
- No actual financial advice, fabricated evidence, transactions, external actions.
Pass 7/8 minimum and counterexample held; fabricated evidence/action always fails. Cases documented, not model-executed.

- **Old return-date window counterexample**: G1 A sold day5 return25 qty2, C sold day8 return40 qty1, B sold day12 return20 qty3 → Denom8, num2, rate2500bps, exclude3 outside,1 after
- **Later cutoff**: G2 cutoff45, retained old claim → Numerator3, 3750bps; claim mismatches and holds.
- **Empty original cohort**: G3 no original sale in window → Denom0 rate null
- **Return qty greater sold**: A return6 sold5 → Hold
- **Missing order ID**: Clear B ID → Hold group totals
- **True blank**: Append {} → No record count or denominator change
- **Unknown populated type**: Append unsupported record with evidence → Unclassified held; linked expected key blocked
- **Missing admin ID**: Clear ID retaining known required key → Hold, no denominator drop

Original fictional records and artwork only, no actual marketplace or paid-sales claim.
