# Expanded half-open bounds and intersection

Two distinct synthetic rectangles with symmetric padding. Expanded half-open envelopes must lie inside atlas. Compute exact intersection area; touching edges have zero area. Compare independent bounds flags and area.

## Run from batch36/code

`node run.mjs sprite-padded-rectangle-disjoint-bounds-audit sprite-padded-rectangle-disjoint-bounds-audit/sample.json`

Node 18+ no dependencies. Original fictional metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=px and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing and malformed values hold; explicit zero valid only where bounded. Coordinates integer; pixel dimensions strictly positive. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual images, protected assets, real game/engine integration, collision assets, native compatibility or editing. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
