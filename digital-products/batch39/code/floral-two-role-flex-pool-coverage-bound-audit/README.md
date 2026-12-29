# Role deficits before pooled coverage

Two distinct role records with demand/assigned stock and separately evidenced flexible stock alias. Deficits a,b clamp independently, U=max(0,a+b−S), V=max(0,S−a−b), C=dA+dB−U. No allocation or stock action.

## Run from batch39/code

`node run.mjs floral-two-role-flex-pool-coverage-bound-audit floral-two-role-flex-pool-coverage-bound-audit/sample.json`

Node 18+ no dependencies. Original fictional count records only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=count and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing or malformed values hold with no fabricated quantities; explicit zero valid only where bounded. Calculated quantities retained on valid evidence with claim mismatch. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual purchasing, inventory actions, flower design, substitution recommendations, pricing, or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
