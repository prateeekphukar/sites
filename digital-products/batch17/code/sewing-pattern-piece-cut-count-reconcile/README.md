# Sewing Pattern Piece Cut Count Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs sewing-pattern-piece-cut-count-reconcile sewing-pattern-piece-cut-count-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Version and view aliases. Required type expected has id/evidence, piece/variant, version/view, integer count ≥0. Observation type cut has unique id/evidence, same piece/variant/version/view, integer count ≥0.

## Evidence policy
Explicit zero evidence valid, absent unknown. Duplicate/conflicting, extra, count short/over and wrong version held. Known key remains denominator despite missing admin ID. No copyrighted pattern or actual cutting guidance.

Review all held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected artwork or content, credentials, external calls or account changes.
