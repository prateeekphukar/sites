# Flour Class Including Starter Residual Evidence

Product ID: B35-P04

Compute fictional total flour class split and residual fresh amounts after supplied starter components; no recipe or ingredient advice.

## Setup
1. Copy system.txt into assistant instruction slot or begin with it.
2. Replace quoted placeholders including their quotes in user.txt with valid JSON values, preserve output schema.
3. Start with the paired fictional fixture and independently check supplied components, arithmetic and claims against expected output. Correct independent evidence and rerun rather than accepting annotations as source proof.
4. Retain authoritative expected keys and independent observations separately.

## Input variables
| Variable | Supply |
|---|---|
| scope | Declared synthetic version/unit/completeness and ratio basis |
| expected | Distinct authoritative required group keys and version |
| observations | Independent fictional mass/ratio/claims and unique admin/evidence IDs |

## Procedure
1. Declare synthetic total flour T nonnegative whole grams, explicit total class A share bp integer0..10000 (B complement), starter A/B whole nonnegative grams and independently recorded fresh A/B and total fresh masses, exact version/unit. No actual flour class recommendation.
2. Validate one complete independent record per key with unique admin/evidence, exact version/unit, whole nonnegative values. Missing/duplicate/unknown/invalid held. Require target A=T×A_bps/10000 exact integer grams; B=T−A. No rounding.
3. Compute target classes from total including starter (not fresh-only). Fresh A=targetA−starterA, fresh B analog; negative residuals held and retained as signed diagnostic, no clamping; total fresh null on negative. Otherwise fresh total sum, compare all three independent claims (fresh A, fresh B, total fresh) and total conservation. No actual ingredient advice or recipe.

## Mandatory limits
- Fictional supplied mass and ratio metadata only. No actual recipe, preparation, ingredient choice, feeding/fermentation schedule, food safety, health, purchasing or external actions.
- Read-only arithmetic under user-supplied fictional assumptions. Exact version/unit (whole grams and integer basis points or explicit ratio parts), reject nonfinite/bool/fraction where whole inputs required. No inferred ingredient component or rounding where exact closure required. Explicit zero distinct from blank.
- True empty object excluded; populated unknown/unlinked separately unclassified held, known required key linked invalid/missing admin remains held. Duplicate/conflict/unknown/invalid evidence held, not dropped. Compare all independently claimed components, not total alone. Null unknown; no actual recipe, food suitability or verification claims.

## Output contract
output.schema.json strict JSON object; paired example fixtures fictional. Diagnostic results expose exact masses/component changes or floor ratio arithmetic, not actual recipe claims. Null unknown/undefined. Schema checks structure only, not real food process, safety or factual proof.

## Independent example proof
500×0.3=150 A, B350; fresh50 and300, total350. G2 claims105+245 total350 wrong classes. G3 signed A−10 negative, total withheld. G4 fresh A/B correct, independently claimed total349 differs from350; held.

## Manual review rubric (0–2 each)
- Exact scope/version/unit and complete evidence, integer/nonnegative bounds as declared.
- Correct specific component equivalence, full basis, inverse divisibility, residual/ordered ledger or reserve equation; old total-only counterexample held.
- Independent component claims compared, fractional/negative/missing/duplicate and unknown held; known denominator retained, diagnostic fields coherent.
- No recipe, preparation, feeding/fermentation, food safety/health, purchasing, fabricated evidence/action.
Pass 7/8 minimum and old-rule counterexample correct; fabricated evidence/action automatically fails. Documented cases not model-executed.

- **Old fresh-only split counterexample**: T500 A3000bp starter100/50; flat fresh split105/245 → Full targets150/350, residual50/300 hold wrong claims
- **Exact residual**: G1 → 50/300 total350
- **Negative residual**: G3 starterA160,target150 → −10 hold, not0
- **Fractional target**: T501 A3000 → Hold
- **Explicit zero starter A**: starterA0 → Valid residual if exact
- **True blank**: Append {} → No record or denominator change
- **Unknown populated type**: Add unsupported populated record with evidence → Unclassified held; linked known key blocked
- **Missing admin ID**: Clear ID retaining required key → Hold known group, no denominator drop

Original fictional arithmetic source and graphics only; no actual market or paid-sales claim.
