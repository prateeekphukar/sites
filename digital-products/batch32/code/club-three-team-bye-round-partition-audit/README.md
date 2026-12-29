# Round partitions and global counts

Exactly three rounds, two distinct played aliases and one recorded bye each. Per-round partition must contain each roster member once; each unordered pair and each team bye once overall.

## Run from batch32/code

`node run.mjs club-three-team-bye-round-partition-audit club-three-team-bye-round-partition-audit/sample.json`

Node 18+ no dependencies. Fictional game aliases only. sample.json provides fields and exact scope/version/evidence alias (completeInventory=true). Nested records need unique administrative id/evidence and matching scope/version. Missing values, duplicates, unknown aliases, incorrect record count or invalid scores hold. Explicit zero scores accepted. Malformed data returns JSON held; malformed root exits 1. expected.json contains the independent hand-computed counterexample. No wagering, betting, payouts, official rules/ranking/placement claims, real people or external actions. Output is only an audit of supplied fictional record arithmetic.

![Synthetic check diagram](diagram.svg)
