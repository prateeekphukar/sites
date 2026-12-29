# Pottery Studio Piece Pickup Evidence

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs pottery-studio-piece-pickup-evidence pottery-studio-piece-pickup-evidence/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Batch/revision and offset effective/cutoff inclusive. Expected type expected id/piece/owner and same scope. Observed type observed same plus unique id/evidence,time and collected/waiting/missing state.

## Evidence policy
Explicit waiting or missing recorded separately from no observation. Duplicate, wrong coded owner or stale/outside window held. No real identities, actual custody or legal ownership claims, no kiln/food/safety advice.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No real personal data, copyrighted design, machine operation or settings, filesystem scan, backup/restore action, credentials, external calls or account changes.
