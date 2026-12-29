# Exhaustive three-item subset ranking

Three distinct fictional metadata records at positions 1,2,3 (bits 1,2,4); indivisible integer minutes and priority. Enumerate masks within cap, maximize priority then item count, minimize minutes then numeric mask. No actual scheduling.

## Run from batch41/code

`node run.mjs study-three-item-indivisible-capacity-mask-audit study-three-item-indivisible-capacity-mask-audit/sample.json`

Node 18+ no dependencies. Original fictional review-record arithmetic only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=minute and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing or malformed values hold with no fabricated quantities; explicit zero valid only where bounded. Calculated quantities retained on valid evidence with claim mismatch. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual study timetable, interval advice, grades/exam predictions, student details, notifications or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
