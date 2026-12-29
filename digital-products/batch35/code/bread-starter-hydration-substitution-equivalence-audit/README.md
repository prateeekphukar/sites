# Preserve stated flour and total water

Synthetic starter mass/hydration bps and fresh water records; exact integer gram divisions only. Retain original starter flour, recompute water and adjusted fresh water, compare independent new mass and added-water claims.

## Run from batch35/code

`node run.mjs bread-starter-hydration-substitution-equivalence-audit bread-starter-hydration-substitution-equivalence-audit/sample.json`

Node 18+ no dependencies. Original fictional gram arithmetic metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=g and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing and malformed values hold; explicit zero is valid only in fields whose lower bound permits it. Positive component denominators, safe integer arithmetic, exact division where specified, floor whole bps for displayed ratios. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual recipe, ingredient preparation, process timing, biological, food safety, dietary or practical baking guidance or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
