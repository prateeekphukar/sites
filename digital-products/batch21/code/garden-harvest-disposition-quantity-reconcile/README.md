# Garden Harvest Disposition Quantity Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs garden-harvest-disposition-quantity-reconcile garden-harvest-disposition-quantity-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Batch/revision/crop aliases, unit kg/g/lb/count, declared nonnegative total, boolean completeRecords and zeroEvents. Type disposition events have unique id/disposition/evidence, same exact scope, state retained/shared/recorded-loss/other, nonnegative amount ≤1e9, 3 decimals maximum or whole count.

## Evidence policy
Zero-event affirmation must match absence and completeness. Unknown/duplicate/stale/mixed/invalid held. Complete recorded allocation produces remainder; over-allocation or unexplained remainder held. No preservation, food safety, tax or inventory action.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
