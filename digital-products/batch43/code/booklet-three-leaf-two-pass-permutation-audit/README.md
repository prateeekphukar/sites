# Explicit two-pass permutation comparison

Exactly three distinct fictional leaf aliases in each pass, independent evidence per record, positions 1..3. Declared reverse or same permutation; compare each second-pass alias against expected order, not only set equality.

## Run from batch43/code

`node run.mjs booklet-three-leaf-two-pass-permutation-audit booklet-three-leaf-two-pass-permutation-audit/sample.json`

`node run.mjs booklet-three-leaf-two-pass-permutation-audit booklet-three-leaf-two-pass-permutation-audit/adversarial.json`

Node 18+ no dependencies. Original fictional page/count records only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=record and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Literal aliases use ASCII letters/digits, dot, underscore, colon and hyphen; wildcard, blank, whitespace or malformed values hold. Explicit zero valid only where bounded, BLANK sentinel exact where applicable. Canonical result normalization: JSON object properties as shown in expected.json; numeric quantities exact integers, string labels literal, invalid data yields held with reason and no derived quantities; valid arithmetic with disagreement/shortfall yields held with computed records. Canonical and adversarial fixtures independently hand-calculated, actual CLI tested by test.mjs. Malformed root exits 1. No actual PDF, page contents, copyrighted material, printer operation or external actions.

![Synthetic arithmetic diagram](diagram.svg)
