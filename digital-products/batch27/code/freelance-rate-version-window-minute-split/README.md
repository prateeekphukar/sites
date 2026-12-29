# Freelance Rate Version Window Minute Split

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs freelance-rate-version-window-minute-split freelance-rate-version-window-minute-split/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Session/client/project aliases, 0–2880 session start/end, completeWindows boolean. Exactly two window type window records with distinct version/id/evidence, exact scope, start/end, integer fictional pointsPerMinute 0–1e6. Optional recorded type recorded id/evidence/scope, totalPoints, separate breakdown of version/minutes/points/evidence (two unique).

## Evidence policy
Clip windows to session; coverage exactly one (no gap/overlap). Calculate version contributions only complete. No cash, rate recommendation, charges or currency.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Fictional numbered minutes only; no real worker/client data, surveillance, payroll, labor law, tax, contracts, actual payment, calendar/communication, external actions or choosing policies.
