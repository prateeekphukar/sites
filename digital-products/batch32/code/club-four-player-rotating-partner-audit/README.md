# Partners once, opponents twice

Three declared rounds each two opposing partner pairs, per-round partition of four aliases. Each of six unordered partner pairs exactly once; opponent pairs exactly twice. Report repeated and missing pair counts.

## Run from batch32/code

`node run.mjs club-four-player-rotating-partner-audit club-four-player-rotating-partner-audit/sample.json`

Node 18+ no dependencies. Fictional game aliases only. sample.json provides fields and exact scope/version/evidence alias (completeInventory=true). Nested records need unique administrative id/evidence and matching scope/version. Missing values, duplicates, unknown aliases, incorrect record count or invalid scores hold. Explicit zero scores accepted. Malformed data returns JSON held; malformed root exits 1. expected.json contains the independent hand-computed counterexample. No wagering, betting, payouts, official rules/ranking/placement claims, real people or external actions. Output is only an audit of supplied fictional record arithmetic.

![Synthetic check diagram](diagram.svg)
