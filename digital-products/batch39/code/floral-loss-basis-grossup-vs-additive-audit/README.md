# Two explicit percentage bases

Synthetic count N and basis points p. Compare additive ceil(N×(10000+p)/10000) with gross-up ceil(N×10000/(10000−p)), and gap. Pure arithmetic, not actual loss guidance.

## Run from batch39/code

`node run.mjs floral-loss-basis-grossup-vs-additive-audit floral-loss-basis-grossup-vs-additive-audit/sample.json`

Node 18+ no dependencies. Original fictional count records only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=count and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing or malformed values hold with no fabricated quantities; explicit zero valid only where bounded. Calculated quantities retained on valid evidence with claim mismatch. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual purchasing, inventory actions, flower design, substitution recommendations, pricing, or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
