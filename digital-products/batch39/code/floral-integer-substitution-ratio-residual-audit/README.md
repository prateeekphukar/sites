# Only whole declared ratio batches

Independent synthetic primary/substitute aliases with supplied counts P,A. For N demand and explicit ratio r:s, k=min(floor((N−P)/r),floor(A/s)). Compute equivalent, consumed, unmet and unused. No real substitution decision.

## Run from batch39/code

`node run.mjs floral-integer-substitution-ratio-residual-audit floral-integer-substitution-ratio-residual-audit/sample.json`

Node 18+ no dependencies. Original fictional count records only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=count and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing or malformed values hold with no fabricated quantities; explicit zero valid only where bounded. Calculated quantities retained on valid evidence with claim mismatch. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual purchasing, inventory actions, flower design, substitution recommendations, pricing, or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
