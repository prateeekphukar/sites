# Final slot provenance by semi

Exactly four distinct seeded aliases in roster order (A/B, C/D). Completed unequal semi scores; winner from each semi must match the corresponding supplied final slot. No tie resolution invented.

## Run from batch32/code

`node run.mjs club-semifinal-final-participant-provenance club-semifinal-final-participant-provenance/sample.json`

Node 18+ no dependencies. Fictional game aliases only. sample.json provides fields and exact scope/version/evidence alias (completeInventory=true). Nested records need unique administrative id/evidence and matching scope/version. Missing values, duplicates, unknown aliases, incorrect record count or invalid scores hold. Explicit zero scores accepted. Malformed data returns JSON held; malformed root exits 1. expected.json contains the independent hand-computed counterexample. No wagering, betting, payouts, official rules/ranking/placement claims, real people or external actions. Output is only an audit of supplied fictional record arithmetic.

![Synthetic check diagram](diagram.svg)
