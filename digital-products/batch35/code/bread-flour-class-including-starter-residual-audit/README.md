# Class-specific residuals, not total alone

Exact class A target from supplied total and bps; B is remainder. Subtract independent recorded starter A/B components to compute fresh A/B. Negative class residual holds even if aggregate fresh amount remains positive.

## Run from batch35/code

`node run.mjs bread-flour-class-including-starter-residual-audit bread-flour-class-including-starter-residual-audit/sample.json`

Node 18+ no dependencies. Original fictional gram arithmetic metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=g and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing and malformed values hold; explicit zero is valid only in fields whose lower bound permits it. Positive component denominators, safe integer arithmetic, exact division where specified, floor whole bps for displayed ratios. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual recipe, ingredient preparation, process timing, biological, food safety, dietary or practical baking guidance or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
