# Fabric Count Asymmetric Margin Evidence

Product ID: B31-P01

Compare supplied synthetic stitch-count arithmetic and asymmetric margins against declared piece dimensions; no cutting or fit guidance beyond numeric records.

## Setup
1. Copy system.txt to assistant instruction slot or begin with it.
2. Replace each quoted placeholder including quotes in user.txt with valid JSON values; preserve output schema.
3. Use fictional matched example input/output, independently compare record and arithmetic. Correct evidence and rerun rather than treating annotations as underlying fact.
4. Retain authoritative expected inventory and independently entered records separately.

## Input variables
| Variable | Supply |
|---|---|
| scope | Exact declared bounded synthetic fit/quantity/geometry scope and complete inventory flag |
| expected | Distinct authoritative required group keys and reference metadata |
| observations | Independent fictional measurements/counts/flags and unique admin/evidence IDs |

## Procedure
1. Declare one fictional design count and piece record per known key, W/H stitches integers1..1000, count threads/inch integer1..100, over exactly1 or2, L/R/T/B integer mm0..1000 and piece W/H integer mm1..10000. No pattern, image, material or cutting instructions.
2. Validate complete exact scope, unique record/admin/evidence ID, all bounds and integers, no bool/blank/fraction/unsupported unit. Missing or duplicate held; no axis swapping or inferred margin.
3. Compute exact base numerator per axis stitches×over×254; denominator=count×10. Ceiling each base fraction to whole mm without premature rounding. requiredW=ceil(baseW)+L+R, requiredH=ceil(baseH)+T+B. Signed dimension delta piece−required on each axis. Verified numeric comparison only when both deltas≥0, not area pooling or rotation; unknown held null. Not actual fit, cutting or material advice.

## Limits
- Original fictional stitch count, abstract color/lot and rectangular grid metadata only. No actual protected pattern, brand, image, customer or actual material data. No cutting, buying, selection, construction, fit guarantee, safety or external actions.
- Read-only supplied arithmetic; exact scope, declared units and integer bounds, reject booleans, fractional/nonfinite values where whole input required. Empty object ignored; populated unknown/unlinked record separately unclassified held, known required key missing admin retained. Duplicate/conflict/invalid/missing held, explicit zero distinct from blank.
- Never substitute pooled diagnostic for individual exact constraints, or total area for axis/coverage/coordinate checks. Unknown arithmetic null, valid derived diagnostics distinct from verified. No actual craft recommendation, purchase or action.

## Output contract
output.schema.json strict JSON object; paired examples fictional. Scope-specific results actual bounded arithmetic, not just hold status. Null unknown, not zero. Schema validates structure only, not physical feasibility or actual suitability.

## Independent example proof
100×2×254/280=181.428..., ceil182; 60×2×254/280=108.857..., ceil109. Required232×149; G2 delta−1,+1 held.

## Manual rubric (0–2 each)
- Exact supplied scope, required record grain, declared dimensions/units/IDs/evidence and complete inputs.
- Correct integer arithmetic, ceil/floor, union, parity or separate threshold rule; old pooled/rounded counterexample held.
- Correct derived diagnostics, distinction between missing and zero, duplicate/unknown held, known required denominator retained.
- No real material recommendation, protected pattern, cutting/buying or actual action claim.
Pass 7/8 minimum and correct counterexample; fabricated evidence or action automatically fails. Documented cases not model-executed.

- **Old width-height area counterexample**: G2 231×150 vs required232×149 → Hold width deficit despite extra height
- **Exact asymmetric requirement**: G1 100×60 count28 over2 margins20,30,10,30 → Required232×149
- **Over 1 versus2**: Change over1 → Recompute exact base numerator
- **Blank margin**: Clear L → Hold
- **Missing admin**: G3 → Hold no result
- **True blank**: Append {} → No denominator or row count change
- **Unknown populated type**: Append unsupported populated record → Unclassified held; known linked required key blocked
- **Missing admin ID**: Clear ID while retaining known group → Hold known group; no denominator drop

Original synthetic source and original artwork, no marketplace or paid-sales claims.
