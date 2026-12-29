# Backward arithmetic and signed slack

Explicit fictional deadline E/start S, buffer b and two gaps. r3=E−b, r2=r3−g2, r1=r2−g1, signed slack=r1−S; feasible iff nonnegative. Negative derived indices allowed, not schedule advice.

## Run from batch41/code

`node run.mjs study-deadline-backward-spacing-slack-audit study-deadline-backward-spacing-slack-audit/sample.json`

Node 18+ no dependencies. Original fictional review-record arithmetic only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=day and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing or malformed values hold with no fabricated quantities; explicit zero valid only where bounded. Calculated quantities retained on valid evidence with claim mismatch. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual study timetable, interval advice, grades/exam predictions, student details, notifications or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
