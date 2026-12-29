# Garden Harvest Container Net Weight Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs garden-harvest-container-net-weight-reconcile garden-harvest-container-net-weight-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Batch/revision/crop aliases, unit kg/g/lb, nonnegative reportedNet. Expected type expected id/container and exact scope/unit; observed type observed same plus id/evidence, gross and tare nonnegative amounts ≤1e9 with up to 3 decimals.

## Evidence policy
Integer thousandths arithmetic; gross must be ≥ tare. Explicit zero allowed. Duplicate/stale/missing/mixed/extra held; only complete unique evidence yields calculated net/difference. No unit conversion or food/agronomy advice.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
