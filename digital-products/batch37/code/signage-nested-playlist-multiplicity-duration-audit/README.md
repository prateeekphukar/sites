# Nested multiplicity, not deduplicated leaves

Bounded two-level synthetic playlist: exactly one direct leaf and one distinct child with two leaves, explicit counts and repeat multiplier. Compare child and root durations and instance counts, preserving multiplicity.

## Run from batch37/code

`node run.mjs signage-nested-playlist-multiplicity-duration-audit signage-nested-playlist-multiplicity-duration-audit/sample.json`

Node 18+ no dependencies. Original fictional metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=s and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing and malformed values hold; explicit zero valid only where bounded. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual advertising, monetization, scheduled playback, hardware, audience data, integration or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
