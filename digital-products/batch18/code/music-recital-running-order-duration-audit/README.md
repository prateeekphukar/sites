# Music Recital Running Order Duration Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs music-recital-running-order-duration-audit music-recital-running-order-duration-audit/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1; held business result exits normally.

## Input contract
Version alias, optional nonnegative integer windowSeconds. Expected type expected and observed type observed each with id, slot alias, exact version, 1-based unique sequence position, nonnegative integer duration/transition seconds and evidence. Explicit zero valid.

## Evidence policy
Missing/duplicate/out-of-order/stale/unknown slots held. Only complete set yields planned/recorded total and difference; window exceed held with totals reported. No repertoire, audio or scheduling/publishing.

Review all held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
