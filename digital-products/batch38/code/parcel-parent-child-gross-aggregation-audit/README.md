# Parent and child masses are not independent

Two parent records each exactly two linked children; all six logical/admin/evidence aliases unique, positive integer gram masses. Residual per parent must be nonnegative; parent-only vs mixed aggregation and double-count difference compared.

## Run from batch38/code

`node run.mjs parcel-parent-child-gross-aggregation-audit parcel-parent-child-gross-aggregation-audit/sample.json`

Node 18+ no dependencies. Original fictional parcel record arithmetic only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=g and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing or malformed values hold with no fabricated quantities; explicit zero valid only where bounded. Calculated quantities reported for valid evidence with claim mismatches. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No carrier rules, rates, fees, actual shipment, dispute, physical packing or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
