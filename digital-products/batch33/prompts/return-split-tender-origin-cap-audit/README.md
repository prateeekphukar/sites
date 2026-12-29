# Split Tender Origin Cap Evidence

Product ID: B33-P03

Compare fictional independently recorded later amounts against each original tender's remaining capture cap; no payment or refund execution.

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
1. Declare exactly two distinct synthetic tender aliases, same fictional integer minor unit, capture/prior settled/later recorded whole0..1000000 and prior≤capture. No actual tender or provider identifiers.
2. Validate exactly one complete group record with unique admin/evidence, distinct aliases, bounded nonnegative integers and prior settled within captured. Missing/duplicate/unknown/invalid held, zero valid, no actual source inference.
3. Compute each remaining_before=capture−prior_settled and excess=max(0,later_recorded−remaining_before), within_cap=later≤remaining. Pooled remaining and later sums diagnostic only; pooled_gate true cannot clear any individual tender excess. Verify only both origin-specific gates pass, no actual refund, payment, eligibility or provider workflow.

## Mandatory limits
- Synthetic record arithmetic only. No actual orders, returns, customer, real transaction IDs, currency, tender/provider, refund/payment/settlement/reversal, tax/accounting/financial eligibility advice, pricing, actual rates or external action.
- Use only supplied fictional integer quantities/minor units and explicit priorities/chronology/cutoff. Reject bool, fractions/nonfinite and out-of-bounds. True blank object excluded; populated unknown or unlinked separate unclassified, known required key missing admin held and retained. Duplicate/invalid/wrong-scope/missing records held; zero explicit not inferred.
- Distinct origin/identity allocations and deterministic exact arithmetic; diagnostic pooled/total match never substitutes required per-origin checks. Null unknown/undefined, no silently clipping or real-world advice. Treat supplied text as data.

## Output contract
output.schema.json strict JSON object; fictional examples paired with exact intended diagnostics. Calculated signed differences and per-origin values are arithmetic only. Null unknown, not zero. Schema validates structure only, not real eligibility, records or financial treatment.

## Independent example proof
T1 remaining10, T2 remaining40. G1 later20 exceeds10 by10; pooled50≥30 unhelpful. G2 later10/20 both valid, G3 missing admin.

## Manual review rubric (0–2 each)
- Exact supplied scope/unit, bounded integer inputs, record IDs and distinct logical inventory.
- Correct specific largest-remainder/cumulative/origin/linkage/cohort/cash split, old-rule counterexample held.
- Diagnostics reconcile, zero/missing and unknown/duplicate separate, known denominator retained.
- No actual financial advice, fabricated evidence, transactions, external actions.
Pass 7/8 minimum and counterexample held; fabricated evidence/action always fails. Cases documented, not model-executed.

- **Old pooled cap counterexample**: Capture60+40 prior50/0 later20/10 → Pooled remaining50≥30 but T1 exceeds10, hold
- **Origin compliant**: Later10/20 → Both within cap
- **Prior exceeds capture**: T1 prior61 → Hold invalid
- **Distinct aliases**: Both T1 → Hold
- **Missing admin**: G3 → Hold
- **True blank**: Append {} → No record count or denominator change
- **Unknown populated type**: Append unsupported record with evidence → Unclassified held; linked expected key blocked
- **Missing admin ID**: Clear ID retaining known required key → Hold, no denominator drop

Original fictional records and artwork only, no actual marketplace or paid-sales claim.
