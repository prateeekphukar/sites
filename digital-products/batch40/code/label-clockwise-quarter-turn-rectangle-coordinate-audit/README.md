# Clockwise half-open rectangle coordinate transform

Synthetic source rectangle contained in frame. Explicit CW90 with top-left x-right y-down. Swap frame dimensions, rotate rectangle boundary x=H−(y+h), y=x, width=h, height=w. Compare six independent observed quantities.

## Run from batch40/code

`node run.mjs label-clockwise-quarter-turn-rectangle-coordinate-audit label-clockwise-quarter-turn-rectangle-coordinate-audit/sample.json`

Node 18+ no dependencies. Original fictional geometry metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=mm and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing or malformed values hold with no fabricated quantities; explicit zero valid only where bounded. Calculated quantities retained on valid evidence with claim mismatch. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual print/cut, physical layouts, machine calibration/settings, artwork, procurement, pricing or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
