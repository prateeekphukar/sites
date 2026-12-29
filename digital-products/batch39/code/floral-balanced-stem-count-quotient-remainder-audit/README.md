# Quotient, remainder and count bounds

For total T and positive number N, derive q=floor(T/N), remainder r, low group N−r, high group r, maximum q+(r>0). Check explicit min/max bounds; independent six claims.

## Run from batch39/code

`node run.mjs floral-balanced-stem-count-quotient-remainder-audit floral-balanced-stem-count-quotient-remainder-audit/sample.json`

Node 18+ no dependencies. Original fictional count records only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=count and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing or malformed values hold with no fabricated quantities; explicit zero valid only where bounded. Calculated quantities retained on valid evidence with claim mismatch. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual purchasing, inventory actions, flower design, substitution recommendations, pricing, or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
