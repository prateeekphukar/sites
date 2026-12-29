# Duration-weighted share, not instance count

Exactly three distinct target/house/filler aliases with positive individual durations and nonnegative counts. Aggregate duration by role; target share floor whole bps; count share separate diagnostic.

## Run from batch37/code

`node run.mjs signage-unequal-slot-airtime-denominator-audit signage-unequal-slot-airtime-denominator-audit/sample.json`

Node 18+ no dependencies. Original fictional metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=s and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing and malformed values hold; explicit zero valid only where bounded. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual advertising, monetization, scheduled playback, hardware, audience data, integration or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
