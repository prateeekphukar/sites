# Workout External Load Volume Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs workout-external-load-volume-reconcile workout-external-load-volume-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Session/revision/exercise/equipment aliases, one declared kg or lb unit, nonnegative reportedTotal (≤1e9, up to three decimal places). Expected type expected id/set and same exact scope/unit; observed type observed same plus id/evidence, nonnegative load ≤1e6 with up to 3 decimals, repetitions integer 0–10000.

## Evidence policy
Integer thousandths arithmetic for load×reps; only complete scope yields total/difference. Missing distinct from zero, wrong unit held, no conversion, body mass, prescriptions or advice.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
