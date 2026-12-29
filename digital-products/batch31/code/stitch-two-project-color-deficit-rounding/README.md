# Aggregate each color, then round separately

Exactly two project aliases and two distinct synthetic colors. Per color sum the two explicitly declared demands, subtract stock once, clamp deficit, ceil by its capacity. Equal-capacity pooled lower bound diagnostic only.

## Run from batch31/code

`node run.mjs stitch-two-project-color-deficit-rounding stitch-two-project-color-deficit-rounding/sample.json`

Node 18+ no dependencies. sample.json provides exact field names and fictional scope/version/evidence alias with completeInventory=true. Nested records, when present, need unique id/evidence and matching scope/version; logical aliases are distinct as declared. Explicit zero is accepted only in fields whose lower bound is zero. Missing input, duplicate ID/evidence, wrong units or bounds hold; data errors return JSON held, malformed root exits 1. expected.json is independently hand-calculated. All outputs are arithmetic metadata only: no fabric instructions, cutting, actual patterns/colors, purchase, allocation or other actions. No guarantee of suitability or real-world fit. Do not supply protected or personal material.

![Synthetic arithmetic diagram](diagram.svg)
