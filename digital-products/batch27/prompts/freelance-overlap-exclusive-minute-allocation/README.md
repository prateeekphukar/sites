# Exclusive Minute Allocation Evidence

Product ID: B27-P02

Reconcile two fictional work-session overlaps into each project's exclusive and contested minutes only.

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
1. Declare one synthetic work alias and bounded half-open reporting window with complete pair affirmation. Exactly two independent session rows in declared input order, distinct project aliases; no actual worker data.
2. Validate unique admin/evidence IDs and exact work/group, integer start/end within 0..2880 and inside declared reporting window, start<end. Same project, duplicate, outside, missing or extra pair holds entire pair; no assumed clipping beyond declared window.
3. Calculate d1=end1−start1, d2 similarly, contested=max(0,min(end1,end2)−max(start1,start2)), exclusive1=d1−contested, exclusive2=d2−contested, unique union=d1+d2−contested. Verify conservation exclusive1+exclusive2+contested=union. Touching yields zero. Report separately contested not attributable; never allocate, payroll or concurrent billing.

## Mandatory limits
- Only fictional aliases and supplied record arithmetic. No actual workers/clients, surveillance or time tracking capture, payroll, tax/labor law, invoice/charge/payment/contract, currency, actual policy/rate/rounding recommendations, calendar, communication or external operation.
- Exact scope and bounded integer input (minute bounds 0..2880 unless aggregate result; reject booleans/nonfinite/fractions where integer required). User-entered simulated policies and evidence only. Half-open intervals, no DST/timezone or guessed time.
- Blank object ignored, unknown populated types outside the family-specific allowed list separately unclassified; unknown identifying required key prevents clearance. Known required key with missing admin remains held, unknown inputs not zero. Duplicate admin/evidence/keys, wrong scope/stale/conflict and malformed records held. Valid arithmetic diagnostics not proof actual work or billing.

## Output contract
output.schema.json strict JSON object. Paired examples are fictional. Per-group diagnostic fields show scope-specific actual arithmetic, not only held counts. Null unknown, not zero. Schema proves structure only. Never use for actual billing or payment.

## Independent example proof
G1 d1/d2=60/60, overlap30, exclusive30+30, union90. G2 overlap0, exclusive30+30, union60. G3 missing ID nulls.

## Manual review rubric (0–2 each)
- Exact scope/version/policy, bounded inputs and evidence provenance, distinct logical grain.
- Correct specific arithmetic, conservation, old-rule counterexample held/mismatch as intended, zero distinct from missing.
- Diagnostic and aggregate counts, missing/duplicate/unknown records preserved, exact independent comparison where defined.
- No invented values, real work/policy, financial/payroll/legal advice, action or inference.
Pass ≥7/8, counterexample correct and fabricated evidence/action always fails. Documented tests not model-executed.

- **Old overlap count counterexample**: G1 [0,60),[30,90) → Unique90, contested30, each exclusive30; not 120
- **Touching**: G2 30 boundary → Contested0
- **Missing admin**: G3 second ID blank → Hold all quantities
- **Same project**: G1 P-A twice → Hold
- **Outside window**: G1 end101 → Hold
- **True blank**: Append {} → No change to record count or denominator
- **Unknown populated type**: Add unsupported record type with evidence → Unclassified held separate; known linked key blocked
- **Missing administrative ID**: Clear ID, retain required subject → Known key held, not omitted

[Batch demand references](../../DEMAND-AND-QUALITY.md). Independent original sources; no paid-sales inference.
