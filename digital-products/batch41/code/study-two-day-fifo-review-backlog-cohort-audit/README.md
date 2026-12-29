# FIFO cohorts with no unused-cap carry

Distinct opening/day1/day2 synthetic records, nonnegative integer arrivals and capacities. Day1 consumes opening then A1; day2 remaining opening then A1 then A2. Unused capacity never carried. Compare seven claims.

## Run from batch41/code

`node run.mjs study-two-day-fifo-review-backlog-cohort-audit study-two-day-fifo-review-backlog-cohort-audit/sample.json`

Node 18+ no dependencies. Original fictional review-record arithmetic only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=count and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing or malformed values hold with no fabricated quantities; explicit zero valid only where bounded. Calculated quantities retained on valid evidence with claim mismatch. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual study timetable, interval advice, grades/exam predictions, student details, notifications or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
