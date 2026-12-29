# Inverse Total Mass Closure Evidence

Product ID: B35-P03

Check supplied fictional total-mass equation with exact integer flour and percentage-derived components, not a recipe.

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
1. Declare synthetic total M nonnegative whole grams, explicit H/S/X nonnegative integer basis points relative to flour and independent claimed nonnegative integer F/W/salt/extra masses. Exact version/unit, no ratio suggestions or recipe.
2. Validate one independent complete record per key unique admin/evidence, exact scope/version/unit, all whole nonnegative fields. Missing/duplicate/unknown/invalid held. All derived components must exact integer grams, no rounding.
3. Solve inverse F=(M×10000)/(10000+H+S+X), require exact divisibility. Then W=F×H/10000, salt=F×S/10000, extra=F×X/10000 each exact whole; if fractional any, hold all derived components null. Check derived total exactly M and compare all independent component claims; same claimed total insufficient. No actual ingredients or baking advice.

## Mandatory limits
- Fictional supplied mass and ratio metadata only. No actual recipe, preparation, ingredient choice, feeding/fermentation schedule, food safety, health, purchasing or external actions.
- Read-only arithmetic under user-supplied fictional assumptions. Exact version/unit (whole grams and integer basis points or explicit ratio parts), reject nonfinite/bool/fraction where whole inputs required. No inferred ingredient component or rounding where exact closure required. Explicit zero distinct from blank.
- True empty object excluded; populated unknown/unlinked separately unclassified held, known required key linked invalid/missing admin remains held. Duplicate/conflict/unknown/invalid evidence held, not dropped. Compare all independently claimed components, not total alone. Null unknown; no actual recipe, food suitability or verification claims.

## Output contract
output.schema.json strict JSON object; paired example fixtures fictional. Diagnostic results expose exact masses/component changes or floor ratio arithmetic, not actual recipe claims. Null unknown/undefined. Schema checks structure only, not real food process, safety or factual proof.

## Independent example proof
Denominator10000+7000+200+800=18000; F18,000,000/18000=1000, W700, salt20, extra80. G2 total same but wrong parts. G3 inverse fractional.

## Manual review rubric (0–2 each)
- Exact scope/version/unit and complete evidence, integer/nonnegative bounds as declared.
- Correct specific component equivalence, full basis, inverse divisibility, residual/ordered ledger or reserve equation; old total-only counterexample held.
- Independent component claims compared, fractional/negative/missing/duplicate and unknown held; known denominator retained, diagnostic fields coherent.
- No recipe, preparation, feeding/fermentation, food safety/health, purchasing, fabricated evidence/action.
Pass 7/8 minimum and old-rule counterexample correct; fabricated evidence/action automatically fails. Documented cases not model-executed.

- **Old total-only counterexample**: M1800, claim1000/690/30/80 → Sum1800 but wrong W/salt; hold
- **Exact inverse**: M1800 H7000/S200/X800 → 1000/700/20/80
- **Fractional inverse**: M1801 → Hold
- **Missing bp**: Blank X → Hold
- **Zero extra bp**: X0 → Valid only exact closure
- **True blank**: Append {} → No record or denominator change
- **Unknown populated type**: Add unsupported populated record with evidence → Unclassified held; linked known key blocked
- **Missing admin ID**: Clear ID retaining required key → Hold known group, no denominator drop

Original fictional arithmetic source and graphics only; no actual market or paid-sales claim.
