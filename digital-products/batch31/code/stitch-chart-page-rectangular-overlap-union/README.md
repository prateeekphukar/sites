# Inclusive overlap subtracted once

Two distinct declared rectangles inside chart bounds. Compute inclusive areas, intersection width and height, union and uncovered cells. Claimed union consistency and full coverage are separate checks.

## Run from batch31/code

`node run.mjs stitch-chart-page-rectangular-overlap-union stitch-chart-page-rectangular-overlap-union/sample.json`

Node 18+ no dependencies. sample.json provides exact field names and fictional scope/version/evidence alias with completeInventory=true. Nested records, when present, need unique id/evidence and matching scope/version; logical aliases are distinct as declared. Explicit zero is accepted only in fields whose lower bound is zero. Missing input, duplicate ID/evidence, wrong units or bounds hold; data errors return JSON held, malformed root exits 1. expected.json is independently hand-calculated. All outputs are arithmetic metadata only: no fabric instructions, cutting, actual patterns/colors, purchase, allocation or other actions. No guarantee of suitability or real-world fit. Do not supply protected or personal material.

![Synthetic arithmetic diagram](diagram.svg)
