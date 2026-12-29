# Nominal versus rational elapsed milliseconds

Explicit synthetic nominal NDF rate r in 24/30/60 and actual rational r×1000/1001. Integer half-up elapsed ms at each rate; signed difference actual−nominal. No media clock actions.

## Run from batch45/code

`node run.mjs timecode-ndf-nominal-clock-drift-audit timecode-ndf-nominal-clock-drift-audit/sample.json`

`node run.mjs timecode-ndf-nominal-clock-drift-audit timecode-ndf-nominal-clock-drift-audit/adversarial.json`

Node 18+ no dependencies. Original fictional number metadata only. sample.json provides exact fields and admin ID, scope/version/evidence alias, unit=ms and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases where stated, matching scope/version/unit. Literal aliases use ASCII letters/digits, dot, underscore, colon and hyphen; wildcard, blank, whitespace or malformed values hold. Explicit zero valid only where bounded. Integer quotient/mod remainder and half-up where declared, no floating decimal rounding; signed delta between normalized integer outputs. Canonical normalized result exact JSON expected.json; invalid holds with reason and no arithmetic, valid claim mismatch retains computed records. Both fixture pairs independently hand-calculated; actual CLI checks defined in test.mjs. Malformed root exits 1. No actual audio/video/media content, production, file manipulation, music or copyrighted material.

![Synthetic arithmetic diagram](diagram.svg)
