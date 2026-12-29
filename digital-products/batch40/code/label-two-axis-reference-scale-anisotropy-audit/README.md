# Exact cross-product anisotropy comparison

Two distinct horizontal and vertical synthetic reference records with intended and measured positive integer dimensions. Floor displayed axis bps separately; exact absolute cross-product compared with tolerance×denominator. No calibration or settings.

## Run from batch40/code

`node run.mjs label-two-axis-reference-scale-anisotropy-audit label-two-axis-reference-scale-anisotropy-audit/sample.json`

Node 18+ no dependencies. Original fictional geometry metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=mm and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing or malformed values hold with no fabricated quantities; explicit zero valid only where bounded. Calculated quantities retained on valid evidence with claim mismatch. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual print/cut, physical layouts, machine calibration/settings, artwork, procurement, pricing or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
