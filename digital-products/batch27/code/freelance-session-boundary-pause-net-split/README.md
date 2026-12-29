# Freelance Session Boundary Pause Net Split

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs freelance-session-boundary-pause-net-split freelance-session-boundary-pause-net-split/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Session/scope aliases, numbered start/end half-open minutes 0–2880 and strict interior boundary. completePauses and zeroPauses booleans. Pause type pause id/pause/evidence exact scope and positive nested start/end. Recorded type recorded id/evidence exact scope, before/after nonnegative minutes.

## Evidence policy
Clip each pause to each side and union overlaps. Empty only explicit complete/no pauses. Same total but wrong split held. No actual time capture, dates/DST, payroll or billing.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Fictional numbered minutes only; no real worker/client data, surveillance, payroll, labor law, tax, contracts, actual payment, calendar/communication, external actions or choosing policies.
