# Signed local anchor without clamping

Source and crop dimensions, crop offset and independent source/local anchor representations. Crop must lie within source; local anchor may be signed/outside crop, reconstructed anchor must be a source pixel.

## Run from batch36/code

`node run.mjs sprite-trim-pivot-source-reconstruction-audit sprite-trim-pivot-source-reconstruction-audit/sample.json`

Node 18+ no dependencies. Original fictional metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=px and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing and malformed values hold; explicit zero valid only where bounded. Coordinates integer; pixel dimensions strictly positive. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual images, protected assets, real game/engine integration, collision assets, native compatibility or editing. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
