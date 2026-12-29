# Planned and actual anchor separation

Two distinct synthetic anchor records with explicit intervals. Planned F=D0+i1, planned next N=F+i2, actual-based R=C+i2, signed drift R−N. Compare four claims, no recommendation.

## Run from batch41/code

`node run.mjs study-planned-vs-actual-anchor-review-drift-audit study-planned-vs-actual-anchor-review-drift-audit/sample.json`

Node 18+ no dependencies. Original fictional review-record arithmetic only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=day and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing or malformed values hold with no fabricated quantities; explicit zero valid only where bounded. Calculated quantities retained on valid evidence with claim mismatch. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual study timetable, interval advice, grades/exam predictions, student details, notifications or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
