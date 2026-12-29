# Orientation-neutral axis deltas

Two independent distinct synthetic snapshot aliases and evidence. Sort each triple ascending, pair absolute differences, report max and within explicit tolerance. Compare all three deltas, maximum and flag.

## Run from batch38/code

`node run.mjs parcel-sorted-snapshot-axis-delta-audit parcel-sorted-snapshot-axis-delta-audit/sample.json`

Node 18+ no dependencies. Original fictional parcel record arithmetic only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=mm and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing or malformed values hold with no fabricated quantities; explicit zero valid only where bounded. Calculated quantities reported for valid evidence with claim mismatches. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No carrier rules, rates, fees, actual shipment, dispute, physical packing or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
