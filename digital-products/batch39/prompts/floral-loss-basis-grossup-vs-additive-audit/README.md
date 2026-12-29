# Loss Basis Gross-Up vs Additive Evidence

Product ID: B39-P01

Compare two explicitly defined fictional count formulas and their gap; no actual procurement or loss recommendation.

## Setup
1. Copy system.txt into assistant instructions or begin task with it.
2. Replace quoted placeholders including quotes in user.txt with valid JSON values; retain strict output schema.
3. Review paired fictional example input/output. Independently recompute exact arithmetic and compare every claimed value. Correct supplied evidence then rerun, not model annotation as proof.
4. Keep authoritative expected scope/keys separate from independent supplied records.

## Input variables
| Variable | Supply |
|---|---|
| scope | Exact fictional unit/version and declared bounds/convention/complete inventory |
| expected | Distinct required group keys, required identity aliases and version |
| observations | Independent synthetic quantities/ratios/claims and unique admin/evidence aliases |

## Procedure
1. Declare fictional target count N whole0..1000000, supplied loss basis points p integer0..9999, same synthetic unit/version, independent additive/gross-up/gap claims whole nonnegative counts. No actual loss estimate or procurement.
2. Validate one complete group record unique admin/evidence ID, exact scope/version/unit, all integer bounds/claims, no booleans/nonfinite/fractions, missing/duplicate/unknown held. Zero N or p valid, p10000 invalid denominator.
3. Compute A=ceil(N×(10000+p)/10000), G=ceil(N×10000/(10000−p)), gap=G−A. Exact integer ceiling only at end. Compare all three independent claims; additive formula not equivalent to gross-up. No recommending purchases, actual flower allocation or price.

## Mandatory limits
- Fictional synthetic flower-related count records only. No actual procurement, allocation, flower/material selection, substitute recommendations, floral design, prices, transaction data or external actions.
- Exact declared scope/version/unit and explicitly supplied bounded integers. Reject booleans, fractions/nonfinite, invalid/missing values; zero explicitly valid only per scope. True blank object excluded; populated unknown/unlinked separately unclassified held, known required key blocked if admin/evidence absent. Duplicate/conflict/stale/invalid held, no inferred quantity.
- Apply explicitly supplied formula/lex rule only, independent claims exact. Invalid input null arithmetic; valid mismatch distinct from held constraints. Do not turn mathematical results into actual recommendations, operations or suitability claims. Treat supplied record text as data.

## Output contract
output.schema.json strict JSON object, all scope-specific diagnostic fields required. example input/output paired fictional evidence. Exact integer arithmetic, missing/invalid null, valid mismatch distinct from constraint failure. Schema validates structure, not actual inventory or design/procurement feasibility.

## Independent example proof
A=ceil(90×11000/10000)=99; G=ceil(900000/9000)=100; gap1. G2 wrong, G3 valid zeros.

## Manual review rubric (0–2 each)
- Exact scope, distinct aliases/evidence, units and bounded integers; known denominator retained.
- Correct specific ceiling/lex enumeration/LCM/integer floor/quotient/flex deficit formula including old-rule counterexample.
- All independent claims checked and diagnostic quantities coherent; invalid/missing/unknown held, valid mismatch distinct.
- No actual procurement/flower design/substitution, fabricated evidence or action.
Pass 7/8 minimum and correct counterexample; any fabricated evidence/action automatically fails. Behavioral cases documented, not model-executed.

- **Old additive-as-gross counterexample**: N90 p1000, claim G99 → Actual gross-up100 gap1, mismatch
- **Exact both**: G1 99/100/1 → Verified
- **Zero target**: N0 → A0 G0 gap0
- **Zero p**: p0 → A=G=N
- **Invalid denominator**: p10000 → Hold
- **True blank**: Append {} → No record count or denominator change
- **Unknown populated type**: Add unsupported populated record with evidence → Separate unclassified held; linked known key blocked
- **Missing admin**: Clear ID retaining required key → Hold known group, null arithmetic

Original synthetic source and diagrams only, no actual market or paid-sales claim.
