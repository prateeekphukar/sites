# Three-panel width union, limiting height

Three ordered distinct synthetic rectangular panel metadata records; two overlap lengths each less than adjacent widths, combined less than middle width. Net width equals sum minus overlaps, common height equals minimum. Compare claims and each target axis separately.

## Run from batch34/code

`node run.mjs quilt-backing-panel-join-overlap-axis-audit quilt-backing-panel-join-overlap-axis-audit/sample.json`

Node 18+ no dependencies. Original synthetic measurement/count metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing and malformed values hold; explicit zero is valid only in fields whose lower bound permits it. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual quilt pattern, design, image, cutting, procurement, build instructions, material suitability/fit guarantees or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
