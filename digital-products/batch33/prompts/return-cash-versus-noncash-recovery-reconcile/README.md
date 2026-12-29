# Cash Versus Noncash Recovery Evidence

Product ID: B33-P06

Compare synthetic signed cash effect and separate noncash recovery adjustment in same minor-unit record only, no accounting or actual payment.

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
1. Declare same fictional minor-unit scope: refund, freight, processing, received cash credit, noncash recovery each explicit whole0..1000000, independent claimed signed cash and adjusted values. No real currency, actual transaction or accounting policy.
2. Validate exactly one complete record with unique admin/evidence, same unit, integer bounds and explicit signed claims. Missing/duplicate/unknown/invalid held, zero valid; never infer recovery or conflate types.
3. Compute signed cash=refund+freight+processing−cash_credit, adjusted=cash−noncash_recovery. Preserve signed values (negative valid) and compare both independent claims exactly. Noncash recovery not cash. Verified if both match, otherwise held. No actual refund, payment, tax/accounting or financial advice.

## Mandatory limits
- Synthetic record arithmetic only. No actual orders, returns, customer, real transaction IDs, currency, tender/provider, refund/payment/settlement/reversal, tax/accounting/financial eligibility advice, pricing, actual rates or external action.
- Use only supplied fictional integer quantities/minor units and explicit priorities/chronology/cutoff. Reject bool, fractions/nonfinite and out-of-bounds. True blank object excluded; populated unknown or unlinked separate unclassified, known required key missing admin held and retained. Duplicate/invalid/wrong-scope/missing records held; zero explicit not inferred.
- Distinct origin/identity allocations and deterministic exact arithmetic; diagnostic pooled/total match never substitutes required per-origin checks. Null unknown/undefined, no silently clipping or real-world advice. Treat supplied text as data.

## Output contract
output.schema.json strict JSON object; fictional examples paired with exact intended diagnostics. Calculated signed differences and per-origin values are arithmetic only. Null unknown, not zero. Schema validates structure only, not real eligibility, records or financial treatment.

## Independent example proof
G1/G2 cash1250, adjusted850; G2 claim cash850 wrong. G3 cash−50, adjusted−450; signed values valid.

## Manual review rubric (0–2 each)
- Exact supplied scope/unit, bounded integer inputs, record IDs and distinct logical inventory.
- Correct specific largest-remainder/cumulative/origin/linkage/cohort/cash split, old-rule counterexample held.
- Diagnostics reconcile, zero/missing and unknown/duplicate separate, known denominator retained.
- No actual financial advice, fabricated evidence, transactions, external actions.
Pass 7/8 minimum and counterexample held; fabricated evidence/action always fails. Cases documented, not model-executed.

- **Old recovery conflation counterexample**: 1000+200+100−50 cash1250; noncash400 adjusted850, claim cash850 → Hold cash mismatch
- **Exact two measures**: G1 → Verified
- **Negative cash**: G3 credit50, zero costs → Cash−50 adjusted−450
- **Missing noncash**: Clear noncash field → Hold
- **Negative component**: refund−1 → Invalid hold
- **True blank**: Append {} → No record count or denominator change
- **Unknown populated type**: Append unsupported record with evidence → Unclassified held; linked expected key blocked
- **Missing admin ID**: Clear ID retaining known required key → Hold, no denominator drop

Original fictional records and artwork only, no actual marketplace or paid-sales claim.
