# Circular phase distance

Two distinct synthetic screen aliases and unique independently evidenced elapsed metadata, positive cycle length. Tolerance is bounded by floor(cycle/2). Compute phases modulo L, linear distance and shorter circular distance; compare phase and distance claims and tolerance flag.

## Run from batch37/code

`node run.mjs signage-cycle-phase-circular-distance-audit signage-cycle-phase-circular-distance-audit/sample.json`

Node 18+ no dependencies. Original fictional metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=ms and completeInventory=true. Each screen record needs distinct screen alias, unique administrative id/evidence, and matching scope/version/unit. Missing and malformed values hold; explicit zero valid only where bounded. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual advertising, monetization, scheduled playback, hardware, audience data, integration or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
