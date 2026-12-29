# Generation-linked reset component deltas

Two distinct chronological observations on same logical counter. Same generation requires no reset record. Different generation needs exactly one separately evidenced linked reset between observations, explicit old terminal/new opening, then nonnegative deltas.

## Run from batch37/code

`node run.mjs signage-counter-generation-reset-delta-audit signage-counter-generation-reset-delta-audit/sample.json`

Node 18+ no dependencies. Original fictional metadata only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=count and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Missing and malformed values hold; explicit zero valid only where bounded. Malformed data returns JSON held; malformed root exits 1. expected.json contains independent hand-computed counterexample. No actual advertising, monetization, scheduled playback, hardware, audience data, integration or external actions. Arithmetic of supplied fictional records only.

![Synthetic arithmetic diagram](diagram.svg)
