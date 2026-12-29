# Exact doubled coordinates

Chart W/H in boundary frame 0..W/H; doubled center x2=W, y2=H. Odd doubled coordinate is a cell midpoint, even a boundary. Return signed offsets in half-cell units.

## Run from batch31/code

`node run.mjs stitch-chart-center-half-cell-parity stitch-chart-center-half-cell-parity/sample.json`

Node 18+ no dependencies. sample.json provides exact field names and fictional scope/version/evidence alias with completeInventory=true. Nested records, when present, need unique id/evidence and matching scope/version; logical aliases are distinct as declared. Explicit zero is accepted only in fields whose lower bound is zero. Missing input, duplicate ID/evidence, wrong units or bounds hold; data errors return JSON held, malformed root exits 1. expected.json is independently hand-calculated. All outputs are arithmetic metadata only: no fabric instructions, cutting, actual patterns/colors, purchase, allocation or other actions. No guarantee of suitability or real-world fit. Do not supply protected or personal material.

![Synthetic arithmetic diagram](diagram.svg)
