# Pottery Test Tile Record Identity Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs pottery-test-tile-record-identity-reconcile pottery-test-tile-record-identity-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Batch/revision. Expected type expected id/tile/tag, appearance label, source/reference aliases and scope. Observed type observed same plus unique id/evidence, outcome present/not-recorded; absent appearance iff not recorded.

## Evidence policy
Tag identity and synthetic descriptive appearance label exact, conflicting duplicate tags held. Explicit not recorded distinct from missing observation. No art/design files, dimensions, chemistry, kiln settings, recipes or suitability advice.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No real personal data, copyrighted design, machine operation or settings, filesystem scan, backup/restore action, credentials, external calls or account changes.
