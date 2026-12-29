# Explicit Late Step Deduction Evidence

Product ID: B29-P05

Check fictional supplied minute-offset deduction rule and independently reported adjusted points; no actual penalty or deadline advice.

## Setup
1. Copy system.txt into assistant instructions or begin with it.
2. Replace each quoted placeholder including surrounding quotes in user.txt with valid JSON values, preserve strict output schema.
3. Use fictional paired example first; independently verify entered record evidence and arithmetic. Correct source record and rerun; model annotation is not proof.
4. Keep complete required inventory and independent observation metadata separate.

## Input variables
| Variable | Supply |
|---|---|
| scope | Exact synthetic scope/version and complete inventory flag |
| expected | Authoritative distinct logical keys, bounds and explicitly supplied fictional policy |
| observations | Independently recorded synthetic observations and unique admin/evidence aliases |

## Procedure
1. Declare explicitly supplied fictional due/submitted integer minute offsets 0..100000; original earned whole 0..max≤100000 with positive max; grace integer ≥0, step positive whole minutes, deduction whole points per step ≥0, protective floor whole 0..max and explicit policy evidence/revision, complete scope. No actual deadline or penalty advice.
2. Validate input fields exact bounded integers, no missing values. Independent reported adjusted record one unique admin/evidence, same revision/policy alias, integer adjusted within 0..max. Missing/duplicate/stale/wrong/invalid record holds comparison; known required group retained.
3. Compute post_grace=max(0,submitted−due−grace), steps=ceil(post_grace/step), nominal=steps×deduction, adjusted=min(original,max(floor,original−nominal)); actual=original−adjusted. Protective floor never raises original. Compare independently reported adjusted exactly, mismatch separate; missing comparison hold with valid arithmetic separate. No penalty execution, actual grade or institutional policies.

## Mandatory limits
- Fictional practice metadata only; no real people, student grades/coursework, school records, actual grade decisions, prediction, rankings, institutional policies, advice, enrollment, contact or external actions.
- Use only explicitly supplied fictional rules, bounds and evidence. Whole integer input where declared (reject booleans, fractions, nonfinite). Exact fraction cross-products and integer basis points; no rounding before selection. No inferred rule or actual policy.
- True blank object ignored; populated unknown/unlinked record separately unclassified and held, unknown linked known required key prevents clearance. Known required key missing admin remains held, explicit zero valid only as declared, null means unknown or undefined. Duplicates/stale/wrong scope/partial/invalid evidence held. Never claim actual grade or evaluation.

## Output contract
output.schema.json strict JSON object; fictional examples pair with authored expected output. Report exact numerators/denominators or integer basis points as specified, not rounded policy decisions. Null unknown/undefined. Schema checks structure only, not actual facts, grade or arithmetic accuracy.

## Independent example proof
S1 post1 step1 adjusted6; S2 post0 step0 original8; S3 floor5 never raises original3, recorded5 mismatch; S4 post61 step2 adjusted4 but no admin.

## Manual review rubric (0–2 each)
- Correct exact scope, evidence and distinct logical key inventory, explicit supplied rule only.
- Correct arithmetic and old-rule counterexample (cross products, threshold, conditional denominator, cap/floor or distinct totals), no premature rounding.
- Missing/duplicate/unknown held, explicit zero valid, counts reconcile and known required denominator retained.
- No fabricated evidence, real grade/institutional/policy advice, actual action or prediction.
Pass 7/8 minimum and correct counterexample; fabricated evidence/actual action always fails. Documented behavioral cases not model-executed.

- **Old threshold flag counterexample**: Delay11 grace10 step60 deduct2 → One step adjusted6
- **Grace edge**: Delay10 grace10 → Zero deduction
- **Floor above original**: Original3 floor5 → Adjusted3, not 5
- **Step edge**: Post-grace61 step60 → Two steps
- **Missing admin**: S4 record ID blank → Hold comparison
- **True blank**: Append {} → No denominator or record change
- **Unknown populated type**: Add unsupported type with evidence → Unclassified held, known linked key blocked
- **Missing admin**: Remove admin ID while retaining known key → Hold known required key, no denominator drop

[Batch demand references](../../DEMAND-AND-QUALITY.md). Original source, no paid-sales claim.
