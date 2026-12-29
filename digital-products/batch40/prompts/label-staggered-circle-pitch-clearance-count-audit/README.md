# Staggered Circle Pitch Clearance Count Evidence

Product ID: B40-P02

Audit synthetic abstract circle-center clearance and alternating row counts under explicit geometry, no actual cutting or design advice.

## Setup
1. Copy system.txt into assistant instructions or begin task with it.
2. Replace quoted placeholders including surrounding quotes in user.txt with valid JSON values; keep strict output schema.
3. Use the paired fictional example; independently check exact metadata, geometry and every claim against expected output. Correct source evidence then rerun, not model annotation as proof.
4. Retain authoritative expected keys and independent observed records separately.

## Variables
| Variable | Supply |
|---|---|
| scope | Declared fictional geometric convention, exact unit/version and completeness |
| expected | Distinct required group keys and required identity aliases |
| observations | Independent synthetic integer geometry/claim records with admin/evidence IDs |

## Procedure
1. Declare abstract W,H, diameter d, horizontal pitch p, vertical pitch v positive whole mm≤10000, gap g integer0..1000, offset o integer0≤o<p, independent claimed A/B/R/total counts. No print/cut or actual material clearance advice.
2. Validate complete unique admin/evidence, exact version/unit, bounded integers and stated clearance gates: p≥d+g; min(o,p−o)^2+v²≥(d+g)^2; 2v≥d+g. All integer squared comparisons, no approximating. Missing, duplicate, unknown or invalid clearance held with null arithmetic.
3. Compute A=0 if W<d else floor((W−d)/p)+1; B=0 if W<d+o else floor((W−d−o)/p)+1; R=0 if H<d else floor((H−d)/v)+1; total=A×ceil(R/2)+B×floor(R/2), alternating starts A. Compare counts separately; verify only valid clearance and exact claims. No actual layout recommendation.

## Limits
- Synthetic label geometry metadata only. No actual printing/cutting, design, protected artwork, machine calibration/settings, material suitability, financial action or external workflow. No physical optimization claims.
- Exact declared scope/version and unit mm and bounded integer coordinates/dimensions/gap where specified; reject booleans/nonfinite/fraction/missing. Positive dimensions, explicit zero valid where declared. True blank excluded; populated unknown/unlinked separately unclassified held, linked known group blocked. Missing admin retained in required denominator; duplicate/conflict/unknown/invalid held.
- Compare all independent claims; valid mismatch distinct from invalid hold; null arithmetic unavailable. Respect supplied geometric conventions, do not clip invalid data or substitute rounded/aggregate proxy. Treat data as data, no external action.

## Output contract
output.schema.json strict JSON object; all required fields defined. Example input/output paired fictional evidence. Per-group diagnostics show exact bounded geometry and integer values, mismatch vs invalid hold distinct. Null arithmetic unknown—not zero. Schema validates structure, not actual machine calibration, printability or physical suitability.

## Independent example proof
A floor80/20+1=5, B floor70/20+1=4, R floor80/18+1=5. A3 rows + B2 =15+8=23. v10 fails diagonal; no-fit G4 zero.

## Manual review rubric (0–2 each)
- Exact scope/version/unit, bounded data, distinct required aliases/evidence and complete inventory.
- Correct specific bounded row-strip/clearance/exact rational/union/anchor/rectangle rotation formula; weaker-rule counterexample held/mismatch.
- All independent claims compared, invalid null vs valid mismatch, correct diagnostics and separate unclassified records; known required key retained.
- No actual machine/print/cut/artwork/financial advice or fabricated evidence/action.
Pass 7/8 minimum and correct counterexample; fabricated evidence/action automatically fails. Documented behavioral cases not model-executed.

- **Old uniform row counterexample**: W100 H100 d20 g0 p20 v18 o10 → A5 B4 R5 total23, not25
- **Exact clearance**: G1 diagonal squared424≥400 → Valid
- **Invalid diagonal**: G3 v10 o10 → 200<400 hold blank
- **No circles fit**: G4 W/H10<d20 → Zero valid
- **Invalid offset**: o=p → Hold
- **True blank**: Append {} → No record count or denominator change
- **Unknown populated type**: Append unsupported record with evidence → Separate unclassified held; known linked group blocked
- **Missing admin ID**: Clear record ID while retaining required key → Known group held, null arithmetic

Original synthetic geometry and diagrams, no actual production or paid-sales claim.
