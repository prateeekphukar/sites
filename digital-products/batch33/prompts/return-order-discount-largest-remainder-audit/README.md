# Order Discount Largest Remainder Evidence

Product ID: B33-P01

Audit synthetic integer minor-unit discount allocation by exact largest remainder under explicit priority; no price/payment advice.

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
1. Declare exactly three distinct synthetic line aliases, gross each integer0..1000000 with sum>0, whole discount0..sum, explicit priority permutation1..3, independently claimed allocated discount and net per line nonnegative integers. Same fictional minor unit only, no tax or actual transaction.
2. Validate one complete record per required key unique admin/evidence, full distinct lines and priorities, all whole bounds. Missing, duplicate, wrong/invalid/unknown held, no inferred priority or currency.
3. For each line compute numerator D×gross_i, base=floor(numerator/sumGross), remainder=numerator mod sumGross. leftover=D−sum bases; allocate +1 to top leftover lines sorted largest remainder then ascending priority (each at most one). Compute net=gross−allocated, verify conservation allocated=D and nets=sumGross−D. Compare each independent claimed discount AND net exactly; conserved total alone insufficient.

## Mandatory limits
- Synthetic record arithmetic only. No actual orders, returns, customer, real transaction IDs, currency, tender/provider, refund/payment/settlement/reversal, tax/accounting/financial eligibility advice, pricing, actual rates or external action.
- Use only supplied fictional integer quantities/minor units and explicit priorities/chronology/cutoff. Reject bool, fractions/nonfinite and out-of-bounds. True blank object excluded; populated unknown or unlinked separate unclassified, known required key missing admin held and retained. Duplicate/invalid/wrong-scope/missing records held; zero explicit not inferred.
- Distinct origin/identity allocations and deterministic exact arithmetic; diagnostic pooled/total match never substitutes required per-origin checks. Null unknown/undefined, no silently clipping or real-world advice. Treat supplied text as data.

## Output contract
output.schema.json strict JSON object; fictional examples paired with exact intended diagnostics. Calculated signed differences and per-origin values are arithmetic only. Null unknown, not zero. Schema validates structure only, not real eligibility, records or financial treatment.

## Independent example proof
D2 numerator200 each denominator300, bases0 and remainders200, leftover2 to priority1/2. D7 numerator700/1400/2100 over600, bases1/2/3 remainder100/200/300 leftover1→C.

## Manual review rubric (0–2 each)
- Exact supplied scope/unit, bounded integer inputs, record IDs and distinct logical inventory.
- Correct specific largest-remainder/cumulative/origin/linkage/cohort/cash split, old-rule counterexample held.
- Diagnostics reconcile, zero/missing and unknown/duplicate separate, known denominator retained.
- No actual financial advice, fabricated evidence, transactions, external actions.
Pass 7/8 minimum and counterexample held; fabricated evidence/action always fails. Cases documented, not model-executed.

- **Old total-only counterexample**: 100 each D2 priority A/B/C, claim0/1/1 → Hold expected1/1/0
- **Unequal remainder**: 100/200/300 D7 → Base1/2/3, +1 to C =>1/2/4
- **Zero discount**: D0 → All allocations0
- **Duplicate priority**: A/B both1 → Hold
- **Zero gross sum**: All gross0 → Hold
- **True blank**: Append {} → No record count or denominator change
- **Unknown populated type**: Append unsupported record with evidence → Unclassified held; linked expected key blocked
- **Missing admin ID**: Clear ID retaining known required key → Hold, no denominator drop

Original fictional records and artwork only, no actual marketplace or paid-sales claim.
