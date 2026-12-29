# Repeat Credit and Quality Point Evidence

Product ID: B29-P06

Compare fictional completed/withdrawn attempt credit and separately recorded inclusion/earned flags and cap; not GPA or credit eligibility.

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
1. Declare fictional repeat group/version, distinct required attempted course/attempt aliases, explicit complete inventory, stated quality scale alias bounded integer units 0..10000 and authorized unique-group earned cap whole credits with evidence. Credits each integer0..100. No actual academic policy.
2. Validate one independent record per required attempt with unique admin/evidence ID, exact scope/attempt/course alias, explicit completed/withdrawn. Separate stated include_quality YES/NO and earned_credit YES/NO with independent receipt aliases, no assumed threshold. Completed required for earned YES; included quality requires completed and integer points per credit 0..10000, zero valid; blank only if excluded/withdrawn. Withdrawn cannot claim earned or include quality. Missing/duplicate/invalid/unknown/stale held; known required denominator retained.
3. Compute only complete coherent group: raw attempted credits across all attempts, included quality numerator=sum credits×points for include YES and denominator=sum included credits, undefined ratio if denom0. Claimed earned sum across earned YES separate. Excess=max(0,claimed−cap); if excess>0 hold verified earned null, never clip or silently choose an attempt. If no excess verified earned equals claimed. No actual GPA, credit/degree, grade policy recommendation.

## Mandatory limits
- Fictional practice metadata only; no real people, student grades/coursework, school records, actual grade decisions, prediction, rankings, institutional policies, advice, enrollment, contact or external actions.
- Use only explicitly supplied fictional rules, bounds and evidence. Whole integer input where declared (reject booleans, fractions, nonfinite). Exact fraction cross-products and integer basis points; no rounding before selection. No inferred rule or actual policy.
- True blank object ignored; populated unknown/unlinked record separately unclassified and held, unknown linked known required key prevents clearance. Known required key missing admin remains held, explicit zero valid only as declared, null means unknown or undefined. Duplicates/stale/wrong scope/partial/invalid evidence held. Never claim actual grade or evaluation.

## Output contract
output.schema.json strict JSON object; fictional examples pair with authored expected output. Report exact numerators/denominators or integer basis points as specified, not rounded policy decisions. Null unknown/undefined. Schema checks structure only, not actual facts, grade or arithmetic accuracy.

## Independent example proof
G1/G2 raw6; quality3×2+3×4=18, denom6. G1 earned6 cap3 excess3, verified null; G2 earned3 cap3 verified3. G3 missing admin all totals null.

## Manual review rubric (0–2 each)
- Correct exact scope, evidence and distinct logical key inventory, explicit supplied rule only.
- Correct arithmetic and old-rule counterexample (cross products, threshold, conditional denominator, cap/floor or distinct totals), no premature rounding.
- Missing/duplicate/unknown held, explicit zero valid, counts reconcile and known required denominator retained.
- No fabricated evidence, real grade/institutional/policy advice, actual action or prediction.
Pass 7/8 minimum and correct counterexample; fabricated evidence/actual action always fails. Documented behavioral cases not model-executed.

- **Old attempted/earned conflation counterexample**: G1 2 attempts 3 credits each, both quality included and earned YES → Attempted6, quality18/6, claimed6>cap3 hold excess3
- **Separate decisions**: G2 second earned NO but quality YES → Earned3; quality denominators still6
- **Missing admin**: G3 second ID blank → Hold totals
- **Withdrawn earned**: Set G1 A2 withdrawn/earned YES → Hold invalid
- **Zero quality points**: Set G2 A1 quality0 → Valid included zero
- **True blank**: Append {} → No denominator or record change
- **Unknown populated type**: Add unsupported type with evidence → Unclassified held, known linked key blocked
- **Missing admin**: Remove admin ID while retaining known key → Hold known required key, no denominator drop

[Batch demand references](../../DEMAND-AND-QUALITY.md). Original source, no paid-sales claim.
