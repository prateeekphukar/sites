# Decorative Print Batch Piece Outcome Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs decorative-print-batch-piece-outcome-reconcile decorative-print-batch-piece-outcome-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Batch/revision, decorativeType ornament/display-tag, completeCounts boolean, declared object attempted/accepted/rejected integers 0–500. Expected type expected id/piece and same scope; observed type observed same plus id/evidence and accepted/rejected/not-produced state.

## Evidence policy
Missing vs explicit not produced distinct. Unique required keys, count complete evidence only, duplicate/wrong scope/extra held. No technical criteria, machine settings, design or manufacturing advice.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No real personal data, copyrighted design, machine operation or settings, filesystem scan, backup/restore action, credentials, external calls or account changes.
