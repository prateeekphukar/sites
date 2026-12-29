# Identity totals across swapped sides

Exactly two completed games with swapped home/away roles. Accumulate by identity, compare independent claimed totals; unequal only gives higher alias, tied remains unresolved.

## Run from batch32/code

`node run.mjs club-two-leg-swapped-side-aggregate-audit club-two-leg-swapped-side-aggregate-audit/sample.json`

Node 18+ no dependencies. Fictional game aliases only. sample.json provides fields and exact scope/version/evidence alias (completeInventory=true). Nested records need unique administrative id/evidence and matching scope/version. Missing values, duplicates, unknown aliases, incorrect record count or invalid scores hold. Explicit zero scores accepted. Malformed data returns JSON held; malformed root exits 1. expected.json contains the independent hand-computed counterexample. No wagering, betting, payouts, official rules/ranking/placement claims, real people or external actions. Output is only an audit of supplied fictional record arithmetic.

![Synthetic check diagram](diagram.svg)
