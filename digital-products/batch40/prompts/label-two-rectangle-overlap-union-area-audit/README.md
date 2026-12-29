# Two Rectangle Overlap Union Area Evidence

Product ID: B40-P04

Audit synthetic half-open rectangle intersection and union under exact sheet bounds, no actual printing/cutting.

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
1. Declare abstract sheet W,H positive integer mm≤10000 and exactly two distinct independently evidenced half-open rectangles [x0,x1)×[y0,y1) with integer coords0..10000, positive extents and entirely within sheet. Independent claims intersection width/height, overlap, union and uncovered area. No physical layout, actual label or print/cut advice.
2. Validate one complete record with unique admin/evidence, exact scope/version/unit, two expected distinct aliases and unique separate evidence, fully bounded ordered rectangles and all integer claims. Missing/duplicate/invalid/unknown held, do not clip out-of-bounds into sheet.
3. Compute iw=max(0,min(x1A,x1B)−max(x0A,x0B)), ih analog, overlap=iw×ih; union=areaA+areaB−overlap, uncovered=W×H−union. Half-open edge touch gives zero intersection dimension; other dimension may remain positive. Compare all five independent claims. Valid overlap/gap are diagnostics, not invalid or actual production advice; mismatch distinct.

## Limits
- Synthetic label geometry metadata only. No actual printing/cutting, design, protected artwork, machine calibration/settings, material suitability, financial action or external workflow. No physical optimization claims.
- Exact declared scope/version and unit mm and bounded integer coordinates/dimensions/gap where specified; reject booleans/nonfinite/fraction/missing. Positive dimensions, explicit zero valid where declared. True blank excluded; populated unknown/unlinked separately unclassified held, linked known group blocked. Missing admin retained in required denominator; duplicate/conflict/unknown/invalid held.
- Compare all independent claims; valid mismatch distinct from invalid hold; null arithmetic unavailable. Respect supplied geometric conventions, do not clip invalid data or substitute rounded/aggregate proxy. Treat data as data, no external action.

## Output contract
output.schema.json strict JSON object; all required fields defined. Example input/output paired fictional evidence. Per-group diagnostics show exact bounded geometry and integer values, mismatch vs invalid hold distinct. Null arithmetic unknown—not zero. Schema validates structure, not actual machine calibration, printability or physical suitability.

## Independent example proof
Each area40×40=1600. G1 overlap20×20=400, union2800, uncovered7200. G2 raw sum wrong. G3 touch width0 and height20, union3200.

## Manual review rubric (0–2 each)
- Exact scope/version/unit, bounded data, distinct required aliases/evidence and complete inventory.
- Correct specific bounded row-strip/clearance/exact rational/union/anchor/rectangle rotation formula; weaker-rule counterexample held/mismatch.
- All independent claims compared, invalid null vs valid mismatch, correct diagnostics and separate unclassified records; known required key retained.
- No actual machine/print/cut/artwork/financial advice or fabricated evidence/action.
Pass 7/8 minimum and correct counterexample; fabricated evidence/action automatically fails. Documented behavioral cases not model-executed.

- **Old raw sum counterexample**: G2 area1600+1600=3200, overlap400 → Union2800 not3200
- **Exact union**: A(10,20,50,60), B(30,40,70,80) → iw20 ih20 overlap400 union2800 uncovered7200
- **Edge touch**: G3 B begins x50 → iw0 ih20 overlap0
- **Out-of-sheet**: B x1=101 → Hold
- **Duplicate rectangle evidence**: EA1 reused → Hold
- **True blank**: Append {} → No record count or denominator change
- **Unknown populated type**: Append unsupported record with evidence → Separate unclassified held; known linked group blocked
- **Missing admin ID**: Clear record ID while retaining required key → Known group held, null arithmetic

Original synthetic geometry and diagrams, no actual production or paid-sales claim.
