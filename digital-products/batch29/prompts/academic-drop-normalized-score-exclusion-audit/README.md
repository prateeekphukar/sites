# Normalized Score Exclusion Evidence

Product ID: B29-P01

Audit a supplied fictional DROP_ONE_LOWEST_NORMALIZED rule using exact rational comparison; not actual grade decisions.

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
1. Declare complete synthetic group/revision, explicit fictional rule DROP_ONE_LOWEST_NORMALIZED, distinct required assessment IDs, unique positive priority values (lower number tie-break), explicit protected flag per record. At least one droppable and one retained. No actual grading policy.
2. Validate exactly one independently evidenced observed assessment per key, unique admin/evidence ID, exact group/revision, whole earned 0..max <=100000 and max>0, boolean protected, unique priority. Missing/duplicate/invalid/scope conflict holds complete group; known key remains. Validate independent recorded exclusion ID/evidence exact group/revision separately.
3. Compute exact rational comparison among unprotected only: compare a.earned×b.max with b.earned×a.max; lower ratio selected, exact tie lower priority. Never rank raw points or round before selection. Before sums over all valid records, after subtract selected earned and max (both). Retained denominator positive.
4. Compare recorded exclusion alias with selected; exact verified, correct inventory but wrong alias mismatch. Missing record held while valid arithmetic retained. No actual academic decision, recommendation or LMS semantics.

## Mandatory limits
- Fictional practice metadata only; no real people, student grades/coursework, school records, actual grade decisions, prediction, rankings, institutional policies, advice, enrollment, contact or external actions.
- Use only explicitly supplied fictional rules, bounds and evidence. Whole integer input where declared (reject booleans, fractions, nonfinite). Exact fraction cross-products and integer basis points; no rounding before selection. No inferred rule or actual policy.
- True blank object ignored; populated unknown/unlinked record separately unclassified and held, unknown linked known required key prevents clearance. Known required key missing admin remains held, explicit zero valid only as declared, null means unknown or undefined. Duplicates/stale/wrong scope/partial/invalid evidence held. Never claim actual grade or evaluation.

## Output contract
output.schema.json strict JSON object; fictional examples pair with authored expected output. Report exact numerators/denominators or integer basis points as specified, not rounded policy decisions. Null unknown/undefined. Schema checks structure only, not actual facts, grade or arithmetic accuracy.

## Independent example proof
G1 before43/105, lowest exact 40/100, after3/5; recorded A1 wrong. G2 before8/24, A1 protected, A2=A3 exact 1/2, priority2 A3 chosen, after3/14. G3 held.

## Manual review rubric (0–2 each)
- Correct exact scope, evidence and distinct logical key inventory, explicit supplied rule only.
- Correct arithmetic and old-rule counterexample (cross products, threshold, conditional denominator, cap/floor or distinct totals), no premature rounding.
- Missing/duplicate/unknown held, explicit zero valid, counts reconcile and known required denominator retained.
- No fabricated evidence, real grade/institutional/policy advice, actual action or prediction.
Pass 7/8 minimum and correct counterexample; fabricated evidence/actual action always fails. Documented behavioral cases not model-executed.

- **Old raw point counterexample**: G1 3/5 vs 40/100 → Drop A2, not A1
- **Protected lowest**: G2 A1 1/10 protected → Cannot drop
- **Exact tie**: G2 A2 2/4 and A3 5/10 → Drop A3 priority2
- **Duplicate priority**: G2 A2 priority2 → Hold
- **Missing admin**: G3 A2 ID blank → No drop or total
- **True blank**: Append {} → No denominator or record change
- **Unknown populated type**: Add unsupported type with evidence → Unclassified held, known linked key blocked
- **Missing admin**: Remove admin ID while retaining known key → Hold known required key, no denominator drop

[Batch demand references](../../DEMAND-AND-QUALITY.md). Original source, no paid-sales claim.
