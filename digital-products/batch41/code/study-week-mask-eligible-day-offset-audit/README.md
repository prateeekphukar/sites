# Strictly-after day mask arithmetic

Seven explicit bits at day indices 0..6, nonzero. Kth allowed day strictly after D, q complete eligible weeks and residual rank r. Find the rth allowed offset within next seven days. No actual schedule.

## Run from batch41/code

`node run.mjs study-week-mask-eligible-day-offset-audit study-week-mask-eligible-day-offset-audit/sample.json`

Node 18+ no dependencies. Original fictional review-record arithmetic only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=day and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing or malformed values hold with no fabricated quantities; explicit zero valid only where bounded. Calculated quantities retained on valid evidence with claim mismatch. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual study timetable, interval advice, grades/exam predictions, student details, notifications or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
