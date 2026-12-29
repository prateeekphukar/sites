# Per-axis integer grid quantization

Three positive integer mm axes and explicit step. Round each independently upward by the declared step before multiplying. Compare raw volume, grid volume and signed delta claims; no shipment rule.

## Run from batch38/code

`node run.mjs parcel-outer-axis-grid-volume-claim-audit parcel-outer-axis-grid-volume-claim-audit/sample.json`

Node 18+ no dependencies. Original fictional parcel record arithmetic only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=mm and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing or malformed values hold with no fabricated quantities; explicit zero valid only where bounded. Calculated quantities reported for valid evidence with claim mismatches. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No carrier rules, rates, fees, actual shipment, dispute, physical packing or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
