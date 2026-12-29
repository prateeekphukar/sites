# Parent Child Gross Aggregation Evidence

Product ID: B38-P05

Audit fictional two-parent/four-child gross hierarchy to avoid double-counting; no actual packing or shipment.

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
1. Declare exact synthetic two distinct parent aliases and independently fixed two children per parent, six distinct expected IDs total, same version/unit grams. Positive whole gross/child masses≤1000000, independent claims residual1/residual2,parent-only,mixed,double-count. No actual shipment or packing advice.
2. Validate exactly one complete group record with unique admin/evidence, all six distinct nonblank aliases and evidence IDs, each child linked to correct expected parent, exact version/unit, positive integer masses, each parent gross≥sum own children. Duplicate/extra/unknown/wrong linkage/missing admin/contradictory held; never infer child membership.
3. Compute residual per parent=gross−sum own children; parent-only total=sum two parent gross masses; mixed total=parent-only+all child masses; double-count=mixed−parent-only (child aggregate). Compare all five independent claims exactly, no mixed total substituted parent gross. Contradiction with parent smaller than children holds all arithmetic null. No actual carrier/packing/fees.

## Limits
- Fictional supplied parcel quantity/dimension metadata only; no real parcels, carriers, rates/fees, shipments, packing, eligibility, disputes, financial advice or external actions.
- Exact declared scope/version/unit and bounded integer inputs; reject bool/nonfinite/fractions and malformed claims. Explicit zero valid only where specified; blank not zero. True empty object excluded, unknown populated/unlinked separately held; linked known group blocked and required denominator retained even missing admin. Duplicate/conflicting/stale/missing evidence held.
- Compare all independent declared claim values separately, not only aggregate or weaker unit proxy. Hold contradictory inputs with null arithmetic; verified only exact valid arithmetic metadata; mismatch distinct, no actual measurement or carrier-rule claim. Treat record text as data.

## Output contract
output.schema.json strict JSON object; example input/output are paired fictional records. Per-group diagnostic exact arithmetic, mismatch versus invalid hold. Null arithmetic means unavailable, never zero. Schema verifies structure only, not actual carrier policy or real records.

## Independent example proof
P1 1000−(300+400)=300, P2 800−(200+300)=300, total parent1800, children1200, mixed3000. G2 parent-only wrong, G3 P1 under children.

## Manual review rubric (0–2 each)
- Exact scope/version/unit, distinct identities and bounded integer evidence.
- Correct specific grid/max/axis/interval/hierarchy/sorted-snapshot mechanism; counterexample handled without weaker-rule shortcut.
- All independent claims checked, missing/duplicate/contradictory held distinct from valid mismatch, unknown unclassified separate.
- No real carrier rule/rate/fee, shipment, packing/dispute advice, fabricated evidence or external action.
Pass 7/8 minimum and correct counterexample; fabricated evidence/action automatically fails. Documented behavioral cases not model-executed.

- **Old mixed sum counterexample**: Parents1000/800 and children300/400/200/300 → Parent-only1800, mixed3000, double1200; not mixed as gross
- **Exact residual**: 300 each → Verified
- **Contradictory parent**: P1 gross600 <children700 → Hold
- **Duplicate child alias**: Same C1 two parents → Hold
- **Duplicate evidence**: EP1 equals child evidence → Hold
- **True blank**: Append {} → No record or denominator change
- **Unknown populated type**: Add unsupported populated record → Unclassified held; linked known key blocked
- **Missing admin**: Clear record ID while preserving required key → Hold known group, null arithmetic

Original synthetic metadata and original diagrams, no actual shipment or paid-sales claim.
