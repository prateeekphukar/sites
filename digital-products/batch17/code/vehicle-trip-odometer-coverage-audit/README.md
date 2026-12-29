# Vehicle Trip Odometer Coverage Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs vehicle-trip-odometer-coverage-audit vehicle-trip-odometer-coverage-audit/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Version and unit km or mi, window type window with id/window/vehicle, evidence and opening/closing nonnegative integer odometer. Trips type trip with id/evidence and same window/vehicle/version/unit, start/end nonnegative integer odometer.

## Evidence policy
Union counts overlap once, gaps and overlapping ranges reported separately; zero/reversed/outside/duplicates held. No mileage tax, route, driving, maintenance or actual account data.

Review all held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected artwork or content, credentials, external calls or account changes.
