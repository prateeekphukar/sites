# Freelance Rounding Level Minute Comparison

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs freelance-rounding-level-minute-comparison freelance-rounding-level-minute-comparison/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Group/policy aliases, increment 1–60, completeInventory and zeroSessions booleans. Session type session id/session/evidence, same group/policy, integer minutes 0–2880, total exact ≤2880. Optional recorded type recorded exact scope/id/evidence, approach per-session/pooled, reported rounded integer minutes.

## Evidence policy
No default or recommendation. Separate ceiling each vs one ceiling pooled; 0 rounds to 0. Missing recorded approach explicitly unrecorded; invalid/mismatch held. No actual charges.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Fictional numbered minutes only; no real worker/client data, surveillance, payroll, labor law, tax, contracts, actual payment, calendar/communication, external actions or choosing policies.
