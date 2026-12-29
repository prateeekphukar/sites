# Clockwise Rectangle Quarter Turn Evidence

Product ID: B40-P06

Audit supplied abstract half-open rectangle coordinates after 90° clockwise rotation; no actual artwork, machine action or engine behavior claim.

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
1. Declare abstract source and independently observed distinct aliases/evidence, same exact scope/version/mm. Explicit CW90 top-left x-right/y-down half-open rectangle convention, outer W/H positive integer≤10000, x/y nonnegative integer coords and w/h positive contained rectangle. Six independent observed claims newW,newH,rx,ry,rw,rh.
2. Validate one complete group record unique admin/evidence and distinct expected source/observed aliases and evidence, bounds x+w≤W,y+h≤H, observed dims/coords whole nonnegative and positive extents. Missing/duplicate/unknown/source bounds invalid held. A mismatched observed claim may be invalid as geometry; never clip or correct input.
3. Compute newW=H,newH=W, rx=H−(y+h), ry=x, rw=h,rh=w. Half-open rectangle uses far boundary y+h, not a single pixel transformation. Compare all six independent observed claims exactly; mismatch distinct for valid source and claim fields, invalid input blank. No actual artwork, print/cut or machine calibration.

## Limits
- Synthetic label geometry metadata only. No actual printing/cutting, design, protected artwork, machine calibration/settings, material suitability, financial action or external workflow. No physical optimization claims.
- Exact declared scope/version and unit mm and bounded integer coordinates/dimensions/gap where specified; reject booleans/nonfinite/fraction/missing. Positive dimensions, explicit zero valid where declared. True blank excluded; populated unknown/unlinked separately unclassified held, linked known group blocked. Missing admin retained in required denominator; duplicate/conflict/unknown/invalid held.
- Compare all independent claims; valid mismatch distinct from invalid hold; null arithmetic unavailable. Respect supplied geometric conventions, do not clip invalid data or substitute rounded/aggregate proxy. Treat data as data, no external action.

## Output contract
output.schema.json strict JSON object; all required fields defined. Example input/output paired fictional evidence. Per-group diagnostics show exact bounded geometry and integer values, mismatch vs invalid hold distinct. Null arithmetic unknown—not zero. Schema validates structure, not actual machine calibration, printability or physical suitability.

## Independent example proof
CW outer80×100; rx80−35=45, ry10, width15 height30. G2 rx59 wrong rectangle edge, G3 source outside.

## Manual review rubric (0–2 each)
- Exact scope/version/unit, bounded data, distinct required aliases/evidence and complete inventory.
- Correct specific bounded row-strip/clearance/exact rational/union/anchor/rectangle rotation formula; weaker-rule counterexample held/mismatch.
- All independent claims compared, invalid null vs valid mismatch, correct diagnostics and separate unclassified records; known required key retained.
- No actual machine/print/cut/artwork/financial advice or fabricated evidence/action.
Pass 7/8 minimum and correct counterexample; fabricated evidence/action automatically fails. Documented behavioral cases not model-executed.

- **Old point rotation counterexample**: W100 H80 x10 y20 w30 h15 → rx45 not pixel-point59
- **Exact rectangular turn**: G1 → 80,100,45,10,15,30
- **Out of source**: G3 x90+w30>100 → Hold null
- **Zero origin**: x0 y0 → Valid with contained rect
- **Duplicate source/observed evidence**: Same evidence → Hold
- **True blank**: Append {} → No record count or denominator change
- **Unknown populated type**: Append unsupported record with evidence → Separate unclassified held; known linked group blocked
- **Missing admin ID**: Clear record ID while retaining required key → Known group held, null arithmetic

Original synthetic geometry and diagrams, no actual production or paid-sales claim.
