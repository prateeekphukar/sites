# Complete cells and row-major origin

Bounded synthetic atlas metadata with four independent margins and two gaps. Derive complete cell columns/rows, capacity and zero-based index position, then origin using margins and strides.

## Run from batch36/code

`node run.mjs sprite-grid-row-major-index-origin-audit sprite-grid-row-major-index-origin-audit/sample.json`

Node 18+ no dependencies. Original fictional metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=px and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing and malformed values hold; explicit zero valid only where bounded. Coordinates integer; pixel dimensions strictly positive. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual images, protected assets, real game/engine integration, collision assets, native compatibility or editing. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
