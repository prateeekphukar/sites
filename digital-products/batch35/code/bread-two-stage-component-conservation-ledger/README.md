# Two-stage independent component ledger

Opening flour/water, exactly two distinct chronological synthetic entries; remove each component only up to prior balance, add explicit quantities. Compare both post balances at both stages; no inferred loss.

## Run from batch35/code

`node run.mjs bread-two-stage-component-conservation-ledger bread-two-stage-component-conservation-ledger/sample.json`

Node 18+ no dependencies. Original fictional gram arithmetic metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=g and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing and malformed values hold; explicit zero is valid only in fields whose lower bound permits it. Positive component denominators, safe integer arithmetic, exact division where specified, floor whole bps for displayed ratios. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual recipe, ingredient preparation, process timing, biological, food safety, dietary or practical baking guidance or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
