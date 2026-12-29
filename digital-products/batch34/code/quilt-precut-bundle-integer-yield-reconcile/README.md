# Integer component bottleneck

Three distinct synthetic component aliases. Floor each stock by positive per-bundle requirement, overall capacity=min floors. Subtract capacity×requirement from each stock. Compare capacity/leftovers and requested target.

## Run from batch34/code

`node run.mjs quilt-precut-bundle-integer-yield-reconcile quilt-precut-bundle-integer-yield-reconcile/sample.json`

Node 18+ no dependencies. Original synthetic measurement/count metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing and malformed values hold; explicit zero is valid only in fields whose lower bound permits it. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual quilt pattern, design, image, cutting, procurement, build instructions, material suitability/fit guarantees or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
