# Receipt partition and release caps

Two distinct synthetic receipts: gross=accepted+held+rejected, release≤held independently. Outstanding order minus gross and cancellation. Accepted plus released, remaining held and rejected separate.

## Run from batch42/code

`node run.mjs repair-two-receipt-hold-release-closure repair-two-receipt-hold-release-closure/sample.json`

Node 18+ no dependencies. Original fictional repair record arithmetic only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=count and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Literal aliases use ASCII letters/digits, dot, underscore, colon and hyphen; wildcard, blank, whitespace or malformed values hold. Explicit zero valid only where bounded. Calculated quantities retained on valid evidence with inconsistencies; invalid records withhold output. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed result. No actual repair or diagnosis, warranty/legal or approval advice, purchase, customer identity, real serials, or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
