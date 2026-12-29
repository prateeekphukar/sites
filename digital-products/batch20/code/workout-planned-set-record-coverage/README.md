# Workout Planned Set Record Coverage

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs workout-planned-set-record-coverage workout-planned-set-record-coverage/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Session and revision aliases. Expected type expected has id, exercise/set, session/revision and required/optional policy. Observed type observed same exact keys, id/evidence, state performed/skipped and nonnegative integer repetitions (0–100000).

## Evidence policy
Zero explicit, skipped must have zero repetitions. Optional absent separate. Missing/duplicate/stale/unknown held; recorded includes skipped, never indicates actual completion or fitness. No routines, advice, actual people or health data.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
