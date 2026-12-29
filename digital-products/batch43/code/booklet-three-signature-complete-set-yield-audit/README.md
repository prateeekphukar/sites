# Complete-set bottleneck and leftovers

Three distinct fictional signature aliases, total and explicitly held count. Usable=total−held, complete set count=min usable, target shortfall, leftovers after complete sets, target per-signature deficits.

## Run from batch43/code

`node run.mjs booklet-three-signature-complete-set-yield-audit booklet-three-signature-complete-set-yield-audit/sample.json`

`node run.mjs booklet-three-signature-complete-set-yield-audit booklet-three-signature-complete-set-yield-audit/adversarial.json`

Node 18+ no dependencies. Original fictional page/count records only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=count and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Literal aliases use ASCII letters/digits, dot, underscore, colon and hyphen; wildcard, blank, whitespace or malformed values hold. Explicit zero valid only where bounded, BLANK sentinel exact where applicable. Canonical result normalization: JSON object properties as shown in expected.json; numeric quantities exact integers, string labels literal, invalid data yields held with reason and no derived quantities; valid arithmetic with disagreement/shortfall yields held with computed records. Canonical and adversarial fixtures independently hand-calculated, actual CLI tested by test.mjs. Malformed root exits 1. No actual PDF, page contents, copyrighted material, printer operation or external actions.

![Synthetic arithmetic diagram](diagram.svg)
