# Volume Interval Threshold Evidence

Product ID: B38-P04

Classify fictional bounded dimensional uncertainty relative to explicit threshold, not a shipment limit or policy advice.

## Setup
1. Copy system.txt into assistant instructions or begin with it.
2. Replace each quoted placeholder including quotes in user.txt with valid JSON; preserve strict output schema.
3. Start with paired fictional example. Independently recompute exact arithmetic and compare separate recorded claims. Correct underlying supplied records and rerun, not annotation as proof.
4. Keep independent expected inventory and observation metadata separate.

## Input variables
| Variable | Supply |
|---|---|
| scope | Exact fictional declared scope/version/unit and complete bounded inventory |
| expected | Distinct authoritative required group keys and identity requirements |
| observations | Independently supplied synthetic quantity/dimension/claim metadata with admin/evidence IDs |

## Procedure
1. Declare three positive integer lower/upper synthetic axis bounds each ≤10000 and lower≤upper pairwise, positive integer threshold≤1000000000000, independent claimed min/max and class. Same fictional mm/cubic-mm scope/version; no actual carrier threshold.
2. Validate one complete record per key with unique admin/evidence ID, exact version/unit, exactly three bounded pairs and explicit claims. Invalid reversed bounds, missing/duplicate/unknown held; no estimate or rounding.
3. Product bounds monotone for positive axes: min=product lowers, max=product uppers. BELOW only if max<T; AT_OR_ABOVE if min≥T; otherwise STRADDLES. Equality max=T with min<T straddles, min=T at_or_above. Compare all three claims; valid claimed straddling is verified arithmetic, never actual eligibility. Invalid data null diagnostics.

## Limits
- Fictional supplied parcel quantity/dimension metadata only; no real parcels, carriers, rates/fees, shipments, packing, eligibility, disputes, financial advice or external actions.
- Exact declared scope/version/unit and bounded integer inputs; reject bool/nonfinite/fractions and malformed claims. Explicit zero valid only where specified; blank not zero. True empty object excluded, unknown populated/unlinked separately held; linked known group blocked and required denominator retained even missing admin. Duplicate/conflicting/stale/missing evidence held.
- Compare all independent declared claim values separately, not only aggregate or weaker unit proxy. Hold contradictory inputs with null arithmetic; verified only exact valid arithmetic metadata; mismatch distinct, no actual measurement or carrier-rule claim. Treat record text as data.

## Output contract
output.schema.json strict JSON object; example input/output are paired fictional records. Per-group diagnostic exact arithmetic, mismatch versus invalid hold. Null arithmetic means unavailable, never zero. Schema verifies structure only, not actual carrier policy or real records.

## Independent example proof
Lower product1000 upper1100. T1050 and1100 straddle; T1000 at_or_above; T1101 below. G2 claim BELOW wrong.

## Manual review rubric (0–2 each)
- Exact scope/version/unit, distinct identities and bounded integer evidence.
- Correct specific grid/max/axis/interval/hierarchy/sorted-snapshot mechanism; counterexample handled without weaker-rule shortcut.
- All independent claims checked, missing/duplicate/contradictory held distinct from valid mismatch, unknown unclassified separate.
- No real carrier rule/rate/fee, shipment, packing/dispute advice, fabricated evidence or external action.
Pass 7/8 minimum and correct counterexample; fabricated evidence/action automatically fails. Documented behavioral cases not model-executed.

- **Old boundary counterexample**: G2 max=T1100 min1000 → STRADDLES not BELOW
- **Min equality**: G3 min=T1000 → AT_OR_ABOVE
- **Strict below**: G4 T1101 → BELOW
- **Reversed axis interval**: lower11 upper10 → Hold
- **Zero threshold**: T0 → Hold invalid
- **True blank**: Append {} → No record or denominator change
- **Unknown populated type**: Add unsupported populated record → Unclassified held; linked known key blocked
- **Missing admin**: Clear record ID while preserving required key → Hold known group, null arithmetic

Original synthetic metadata and original diagrams, no actual shipment or paid-sales claim.
