# Catalog Channel Price Snapshot Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs catalog-channel-price-snapshot-reconcile catalog-channel-price-snapshot-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Version, cutoff offset, declared currencies list. Expected type expected and observed type observed have id/evidence, product/variant/channel/market, basis base/sale, version/currency, timestamp, nonnegative integer minor-unit amount.

## Evidence policy
Observation time must be within inclusive effective/cutoff interval. Explicit zero accepted; missing unknown; exact basis/currency/version only. Difference recorded minus declared, no pooling, recommending, FX, taxes, discounts, purchases or catalog changes.

Review held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
