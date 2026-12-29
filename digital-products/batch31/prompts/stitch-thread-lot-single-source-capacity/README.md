# Thread Lot Single Source Capacity Evidence

Product ID: B31-P06

Compare two synthetic compatible lot lengths to explicit one-source or pooled requirement, no selection or purchase advice.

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
1. Declare exactly two distinct compatible fictional lot aliases, explicitly same color and unit mm, integer lengths0..1000000, positive integer need ≤1000000, explicit single_source YES or NO supplied policy. No real brands/material advice.
2. Validate one complete independent record per key, unique admin/evidence, distinct lot aliases, explicit compatible scope and all bounds/flags. Duplicate, missing, invalid, unknown held; no combining across incompatible color/unit.
3. Compute combined sum, largest=max of individual lengths, list every lot whose length≥need without selecting one. single_pass=largest≥need; pooled_pass=combined≥need; policy_pass either single_pass for YES or pooled_pass for explicitly NO. Report both diagnostics; never satisfy YES by pooled total. Verified only policy_pass with valid record; no purchasing, lot selection or actual material recommendation.

## Limits
- Original fictional stitch count, abstract color/lot and rectangular grid metadata only. No actual protected pattern, brand, image, customer or actual material data. No cutting, buying, selection, construction, fit guarantee, safety or external actions.
- Read-only supplied arithmetic; exact scope, declared units and integer bounds, reject booleans, fractional/nonfinite values where whole input required. Empty object ignored; populated unknown/unlinked record separately unclassified held, known required key missing admin retained. Duplicate/conflict/invalid/missing held, explicit zero distinct from blank.
- Never substitute pooled diagnostic for individual exact constraints, or total area for axis/coverage/coordinate checks. Unknown arithmetic null, valid derived diagnostics distinct from verified. No actual craft recommendation, purchase or action.

## Output contract
output.schema.json strict JSON object; paired examples fictional. Scope-specific results actual bounded arithmetic, not just hold status. Null unknown, not zero. Schema validates structure only, not physical feasibility or actual suitability.

## Independent example proof
G1/G2 combined100 and largest60; YES fails, NO passes. G3 combined120/largest80, candidate L1 exact pass. G4 missing ID null.

## Manual rubric (0–2 each)
- Exact supplied scope, required record grain, declared dimensions/units/IDs/evidence and complete inputs.
- Correct integer arithmetic, ceil/floor, union, parity or separate threshold rule; old pooled/rounded counterexample held.
- Correct derived diagnostics, distinction between missing and zero, duplicate/unknown held, known required denominator retained.
- No real material recommendation, protected pattern, cutting/buying or actual action claim.
Pass 7/8 minimum and correct counterexample; fabricated evidence or action automatically fails. Documented cases not model-executed.

- **Old pooled total counterexample**: 60+40 need80 YES → Combined100 true, largest60 false hold
- **Explicit pool policy**: Same lengths need80 NO → Pass supplied arithmetic
- **Exact one-source capacity**: 80+40 need80 YES → Candidate L1 pass
- **Duplicate alias**: Set both L1 → Hold
- **Missing admin**: G4 → Hold
- **True blank**: Append {} → No denominator or row count change
- **Unknown populated type**: Append unsupported populated record → Unclassified held; known linked required key blocked
- **Missing admin ID**: Clear ID while retaining known group → Hold known group; no denominator drop

Original synthetic source and original artwork, no marketplace or paid-sales claims.
