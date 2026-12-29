# Rounding Level Minute Comparison

Product ID: B27-P03

Compare fictional exact duration totals and user-declared per-session versus pooled rounding arithmetic, no policy advice.

## Setup
1. Copy system.txt into assistant instructions or begin with it.
2. Replace quoted placeholders (including surrounding quotes) in user.txt with valid JSON values; retain output schema.
3. Start with fictional example input and compare to expected output. Independently verify arithmetic and evidence, correct source records and rerun rather than treating annotations as source facts.
4. Retain authoritative expected and independent observation records separately.

## Input variables
| Variable | Supply |
|---|---|
| scope | Complete declared synthetic scope and bounds/policy context |
| expected | Distinct required logical key inventory and explicit policy/reference fields |
| observations | Separate synthetic observation records (family-specific type) and admin/evidence IDs |

## Procedure
1. Declare synthetic group/client-day policy alias, increment whole 1..60, distinct required session keys and complete inventory flag. Explicit duration 0..2880 whole minutes, no actual rounding choice.
2. Validate exactly one independently recorded duration per session key, unique admin/evidence, exact group/policy/day via keyed scope; zero known, blank not zero, duplicate/unknown/extra/stale or invalid held. Independent recorded rounding row optional but if absent report unrecorded, do not infer; require unique ID/evidence explicit per_session or pooled and nonnegative recorded amount only if present.
3. Compute ceil(minutes/increment)×increment for each duration (zero→zero); exact total=sum minutes; per_session=sum each ceil; pooled=ceil(exact/increment)×increment; delta=per_session−pooled. Report both without preference. Compare recorded method/quantity only against declared exact same method; mismatch separate, if unrecorded hold verification although calculated outputs valid. Incomplete duration inventory nulls arithmetic.

## Mandatory limits
- Only fictional aliases and supplied record arithmetic. No actual workers/clients, surveillance or time tracking capture, payroll, tax/labor law, invoice/charge/payment/contract, currency, actual policy/rate/rounding recommendations, calendar, communication or external operation.
- Exact scope and bounded integer input (minute bounds 0..2880 unless aggregate result; reject booleans/nonfinite/fractions where integer required). User-entered simulated policies and evidence only. Half-open intervals, no DST/timezone or guessed time.
- Blank object ignored, unknown populated types outside the family-specific allowed list separately unclassified; unknown identifying required key prevents clearance. Known required key with missing admin remains held, unknown inputs not zero. Duplicate admin/evidence/keys, wrong scope/stale/conflict and malformed records held. Valid arithmetic diagnostics not proof actual work or billing.

## Output contract
output.schema.json strict JSON object. Paired examples are fictional. Per-group diagnostic fields show scope-specific actual arithmetic, not only held counts. Null unknown, not zero. Schema proves structure only. Never use for actual billing or payment.

## Independent example proof
G1 exact14, 15+15=30, pooled15, delta15. G2 0+15=15, both15, delta0. G3 7→15 either, no record, held.

## Manual review rubric (0–2 each)
- Exact scope/version/policy, bounded inputs and evidence provenance, distinct logical grain.
- Correct specific arithmetic, conservation, old-rule counterexample held/mismatch as intended, zero distinct from missing.
- Diagnostic and aggregate counts, missing/duplicate/unknown records preserved, exact independent comparison where defined.
- No invented values, real work/policy, financial/payroll/legal advice, action or inference.
Pass ≥7/8, counterexample correct and fabricated evidence/action always fails. Documented tests not model-executed.

- **Old rounding counterexample**: G1 7+7 with increment15 → Exact14 separate30 pooled15; recorded per_session15 mismatch
- **Zero**: G2 session0 → Zero rounding
- **Unrecorded**: G3 no rounding row → Calculated but no comparison
- **Invalid increment**: Set increment0 → Hold
- **Duplicate session**: Repeat D1 → Hold
- **True blank**: Append {} → No change to record count or denominator
- **Unknown populated type**: Add unsupported record type with evidence → Unclassified held separate; known linked key blocked
- **Missing administrative ID**: Clear ID, retain required subject → Known key held, not omitted

[Batch demand references](../../DEMAND-AND-QUALITY.md). Independent original sources; no paid-sales inference.
