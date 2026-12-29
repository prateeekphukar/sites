# Two Stage Component Conservation Evidence

Product ID: B35-P05

Audit supplied fictional two-stage mass ledger with independently claimed component balances, no actual feeding or fermentation instructions.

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
1. Declare fictional opening flour/water nonnegative whole grams and exactly two distinct ordered stage aliases with increasing sequence; separately entered remove/add F/W and independent claimed F/W post each stage. Same version/unit; no actual feeding/fermentation steps or recipe.
2. Validate one complete independent ledger record per key with unique admin/evidence, exact version/unit, all whole nonnegative quantities and distinct chronological stages. Missing/duplicate/unknown/invalid held. For each stage removal separately bounded by derived prior F/W before addition, not offset by added amount.
3. Compute stage1 post=opening−removed+added separately F/W. Stage2 from derived post-stage1 values, never claimed stage1. If invalid over-removal at stage2, hold terminal values null but valid stage1 diagnostics remain. Compare both independent post-stage component claims exactly; terminal matching insufficient if intermediate wrong. No actual procedure or safety/health advice.

## Mandatory limits
- Fictional supplied mass and ratio metadata only. No actual recipe, preparation, ingredient choice, feeding/fermentation schedule, food safety, health, purchasing or external actions.
- Read-only arithmetic under user-supplied fictional assumptions. Exact version/unit (whole grams and integer basis points or explicit ratio parts), reject nonfinite/bool/fraction where whole inputs required. No inferred ingredient component or rounding where exact closure required. Explicit zero distinct from blank.
- True empty object excluded; populated unknown/unlinked separately unclassified held, known required key linked invalid/missing admin remains held. Duplicate/conflict/unknown/invalid evidence held, not dropped. Compare all independently claimed components, not total alone. Null unknown; no actual recipe, food suitability or verification claims.

## Output contract
output.schema.json strict JSON object; paired example fixtures fictional. Diagnostic results expose exact masses/component changes or floor ratio arithmetic, not actual recipe claims. Null unknown/undefined. Schema checks structure only, not real food process, safety or factual proof.

## Independent example proof
Opening100/70. Stage1 100−30+60=130;70−20+40=90. Stage2 130−40+20=110;90−30+50=110. G2 intermediate wrong; G3 over-removal140 invalid.

## Manual review rubric (0–2 each)
- Exact scope/version/unit and complete evidence, integer/nonnegative bounds as declared.
- Correct specific component equivalence, full basis, inverse divisibility, residual/ordered ledger or reserve equation; old total-only counterexample held.
- Independent component claims compared, fractional/negative/missing/duplicate and unknown held; known denominator retained, diagnostic fields coherent.
- No recipe, preparation, feeding/fermentation, food safety/health, purchasing, fabricated evidence/action.
Pass 7/8 minimum and old-rule counterexample correct; fabricated evidence/action automatically fails. Documented cases not model-executed.

- **Old terminal-only counterexample**: G2 stage1 claims120/100 but terminal claims110/110 → Derived stage1 130/90, hold even final exact
- **Exact two-stage**: G1 → 130/90 then110/110
- **Over-removal**: G3 remove140>derived130 → Hold stage2 null
- **Zero removal**: Set stage1 remove0 → Valid arithmetic with matching claims
- **Duplicate sequence**: Both sequence1 → Hold
- **True blank**: Append {} → No record or denominator change
- **Unknown populated type**: Add unsupported populated record with evidence → Unclassified held; linked known key blocked
- **Missing admin ID**: Clear ID retaining required key → Hold known group, no denominator drop

Original fictional arithmetic source and graphics only; no actual market or paid-sales claim.
