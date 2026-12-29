# Ordered dimension provenance

Base positive mm; two ordered distinct synthetic tier records each with four nonnegative side allowances. Compute cumulative width and height; independently compare both axes at both tiers, not final dimensions alone.

## Run from batch34/code

`node run.mjs quilt-sequential-border-dimension-provenance quilt-sequential-border-dimension-provenance/sample.json`

Node 18+ no dependencies. Original synthetic measurement/count metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing and malformed values hold; explicit zero is valid only in fields whose lower bound permits it. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual quilt pattern, design, image, cutting, procurement, build instructions, material suitability/fit guarantees or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
