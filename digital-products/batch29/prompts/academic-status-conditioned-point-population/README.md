# Status Conditioned Point Population Evidence

Product ID: B29-P04

Reconcile explicitly supplied practice status and point denominator participation, no actual grading.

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
1. Declare complete synthetic assessment inventory/group/revision, distinct IDs and positive integer max ≤100000. No real people or grade decisions.
2. Validate exactly one independent status record per item, unique admin/evidence ID, exact group/revision/item/max. GRADED integer earned 0..max (explicit zero valid), MISSING_ZERO explicit earned0, EXCUSED null earned, NOT_GRADED null earned. Unknown/missing cannot infer any status; duplicate/stale/extra/malformed hold group. Known required key retained, count valid statuses separately.
3. Compute complete inventory only: current earned=sum graded+missing zero earned, current possible=sum their max; excused excludes both; pending max=sum NOT_GRADED max. Current fraction if denominator>0, else undefined; final possible=current possible+pending, hypothetical final min=current earned, max=current earned+pending; fraction only positive denominator. No prediction, actual grading or policy advice. If invalid record, full totals null, valid status counts remain diagnostic.

## Mandatory limits
- Fictional practice metadata only; no real people, student grades/coursework, school records, actual grade decisions, prediction, rankings, institutional policies, advice, enrollment, contact or external actions.
- Use only explicitly supplied fictional rules, bounds and evidence. Whole integer input where declared (reject booleans, fractions, nonfinite). Exact fraction cross-products and integer basis points; no rounding before selection. No inferred rule or actual policy.
- True blank object ignored; populated unknown/unlinked record separately unclassified and held, unknown linked known required key prevents clearance. Known required key missing admin remains held, explicit zero valid only as declared, null means unknown or undefined. Duplicates/stale/wrong scope/partial/invalid evidence held. Never claim actual grade or evaluation.

## Output contract
output.schema.json strict JSON object; fictional examples pair with authored expected output. Report exact numerators/denominators or integer basis points as specified, not rounded policy decisions. Null unknown/undefined. Schema checks structure only, not actual facts, grade or arithmetic accuracy.

## Independent example proof
G1 current8/20, pending10, final8..18/30. G2 current8/10, pending10, final8..18/20. G3 missing admin gives null population totals, one valid graded status.

## Manual review rubric (0–2 each)
- Correct exact scope, evidence and distinct logical key inventory, explicit supplied rule only.
- Correct arithmetic and old-rule counterexample (cross products, threshold, conditional denominator, cap/floor or distinct totals), no premature rounding.
- Missing/duplicate/unknown held, explicit zero valid, counts reconcile and known required denominator retained.
- No fabricated evidence, real grade/institutional/policy advice, actual action or prediction.
Pass 7/8 minimum and correct counterexample; fabricated evidence/actual action always fails. Documented behavioral cases not model-executed.

- **Old denominator counterexample**: G1 8/10 graded, missing0/10, excused10, pending10 → Current8/20, final8..18/30 not raw40 denom
- **Excused instead**: G2 A2 excused → Current8/10, final denominator20
- **Explicit pending**: NOT_GRADED null → Pending max only
- **Missing admin**: G3 A2 blank ID → Hold full totals
- **Invalid missing zero**: MISSING_ZERO score1 → Hold
- **True blank**: Append {} → No denominator or record change
- **Unknown populated type**: Add unsupported type with evidence → Unclassified held, known linked key blocked
- **Missing admin**: Remove admin ID while retaining known key → Hold known required key, no denominator drop

[Batch demand references](../../DEMAND-AND-QUALITY.md). Original source, no paid-sales claim.
