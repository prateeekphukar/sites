# Independent axes and exact ceiling

Synthetic count threads/inch and over 1/2; ceil(stitches × over × 254 / (count × 10)) mm per axis, then add its two asymmetric margins. Compare piece axes separately without rotating.

## Run from batch31/code

`node run.mjs stitch-fabric-count-asymmetric-margin-fit stitch-fabric-count-asymmetric-margin-fit/sample.json`

Node 18+ no dependencies. sample.json provides exact field names and fictional scope/version/evidence alias with completeInventory=true. Nested records, when present, need unique id/evidence and matching scope/version; logical aliases are distinct as declared. Explicit zero is accepted only in fields whose lower bound is zero. Missing input, duplicate ID/evidence, wrong units or bounds hold; data errors return JSON held, malformed root exits 1. expected.json is independently hand-calculated. All outputs are arithmetic metadata only: no fabric instructions, cutting, actual patterns/colors, purchase, allocation or other actions. No guarantee of suitability or real-world fit. Do not supply protected or personal material.

![Synthetic arithmetic diagram](diagram.svg)
