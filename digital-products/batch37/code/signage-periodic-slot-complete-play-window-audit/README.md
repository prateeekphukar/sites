# Complete occurrences inside half-open window

Fictional cycle epoch/length, positive slot duration and offset, [a,b) observation window. Count only complete slots with start≥a and end≤b and nonnegative cycle index; null first/last if none.

## Run from batch37/code

`node run.mjs signage-periodic-slot-complete-play-window-audit signage-periodic-slot-complete-play-window-audit/sample.json`

Node 18+ no dependencies. Original fictional metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=s and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing and malformed values hold; explicit zero valid only where bounded. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual advertising, monetization, scheduled playback, hardware, audience data, integration or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
