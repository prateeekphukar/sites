# Half-open intersection and union

Two distinct independently evidenced positive rectangles inside one synthetic frame. Compute half-open intersection width/height, overlap area, union and uncovered frame area, compare all five claims.

## Run from batch40/code

`node run.mjs label-two-rectangle-overlap-union-area-audit label-two-rectangle-overlap-union-area-audit/sample.json`

Node 18+ no dependencies. Original fictional geometry metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=mm and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing or malformed values hold with no fabricated quantities; explicit zero valid only where bounded. Calculated quantities retained on valid evidence with claim mismatch. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual print/cut, physical layouts, machine calibration/settings, artwork, procurement, pricing or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
