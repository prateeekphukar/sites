# Drop-label index arithmetic

Fictional numeric label HH/MM/SS/FF with explicit 30000/1001 DF. Subtract two nominal labels per minute except each tenth; prohibited labels at non-tenth minute start hold. No actual media.

## Run from batch45/code

`node run.mjs timecode-2997-drop-label-index-audit timecode-2997-drop-label-index-audit/sample.json`

`node run.mjs timecode-2997-drop-label-index-audit timecode-2997-drop-label-index-audit/adversarial.json`

Node 18+ no dependencies. Original fictional number metadata only. sample.json provides exact fields and admin ID, scope/version/evidence alias, unit=frame and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases where stated, matching scope/version/unit. Literal aliases use ASCII letters/digits, dot, underscore, colon and hyphen; wildcard, blank, whitespace or malformed values hold. Explicit zero valid only where bounded. Integer quotient/mod remainder and half-up where declared, no floating decimal rounding; signed delta between normalized integer outputs. Canonical normalized result exact JSON expected.json; invalid holds with reason and no arithmetic, valid claim mismatch retains computed records. Both fixture pairs independently hand-calculated; actual CLI checks defined in test.mjs. Malformed root exits 1. No actual audio/video/media content, production, file manipulation, music or copyrighted material.

![Synthetic arithmetic diagram](diagram.svg)
