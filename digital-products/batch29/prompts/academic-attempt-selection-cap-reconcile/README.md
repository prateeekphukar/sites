# Attempt Selection and Cap Evidence

Product ID: B29-P03

Apply explicitly supplied fictional attempt selector and integer basis-point cap to recorded practice metadata; no actual grades.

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
1. Declare fictional assessment/revision, complete distinct expected attempt IDs, unique positive sequence each, explicit LATEST_GRADED or HIGHEST_NORMALIZED rule and cap integer bps 0..10000. No actual attempt choice advice.
2. Validate one independent observation per expected attempt, unique admin/evidence, exact scope, sequence unique, GRADED integer earned/max positive and earned≤max≤100000; PENDING explicitly null earned/max, not eligible or zero. Missing, duplicate, invalid/stale/unknown hold. At least one valid graded required. Separate recorded selection/capped bps evidence must match scope and exact IDs.
3. Select latest sequence among graded for LATEST_GRADED; HIGHEST_NORMALIZED compare exact cross-products, highest ratio wins, exact tie latest sequence. Only then compute floor(earned×10000/max) integer normalized bps and capped=min(normalized, supplied cap). Preserve raw fraction. No actual grade evaluation.
4. Compare independently recorded selected ID AND capped basis points; even equal capped values wrong selected alias mismatch. Hold incomplete or missing independent record.

## Mandatory limits
- Fictional practice metadata only; no real people, student grades/coursework, school records, actual grade decisions, prediction, rankings, institutional policies, advice, enrollment, contact or external actions.
- Use only explicitly supplied fictional rules, bounds and evidence. Whole integer input where declared (reject booleans, fractions, nonfinite). Exact fraction cross-products and integer basis points; no rounding before selection. No inferred rule or actual policy.
- True blank object ignored; populated unknown/unlinked record separately unclassified and held, unknown linked known required key prevents clearance. Known required key missing admin remains held, explicit zero valid only as declared, null means unknown or undefined. Duplicates/stale/wrong scope/partial/invalid evidence held. Never claim actual grade or evaluation.

## Output contract
output.schema.json strict JSON object; fictional examples pair with authored expected output. Report exact numerators/denominators or integer basis points as specified, not rounded policy decisions. Null unknown/undefined. Schema checks structure only, not actual facts, grade or arithmetic accuracy.

## Independent example proof
G1 A1=8000 bps cap7500; G2 A2=7000 cap7000; G3 A1 8000 capped6000 while recorded A2 same 6000, mismatch.

## Manual review rubric (0–2 each)
- Correct exact scope, evidence and distinct logical key inventory, explicit supplied rule only.
- Correct arithmetic and old-rule counterexample (cross products, threshold, conditional denominator, cap/floor or distinct totals), no premature rounding.
- Missing/duplicate/unknown held, explicit zero valid, counts reconcile and known required denominator retained.
- No fabricated evidence, real grade/institutional/policy advice, actual action or prediction.
Pass 7/8 minimum and correct counterexample; fabricated evidence/actual action always fails. Documented behavioral cases not model-executed.

- **Old raw/latest counterexample**: Older80/100 vs newer7/10 → Highest A1, latest A2
- **Pending newer**: A3 PENDING → Not selected
- **Equal cap different selection**: G3 recorded A2 with same cap6000 → Mismatch
- **Exact tie**: A1 80/100, A2 8/10 → Highest latest sequence A2
- **Missing admin**: Clear G1 O1 ID → Hold
- **True blank**: Append {} → No denominator or record change
- **Unknown populated type**: Add unsupported type with evidence → Unclassified held, known linked key blocked
- **Missing admin**: Remove admin ID while retaining known key → Hold known required key, no denominator drop

[Batch demand references](../../DEMAND-AND-QUALITY.md). Original source, no paid-sales claim.
