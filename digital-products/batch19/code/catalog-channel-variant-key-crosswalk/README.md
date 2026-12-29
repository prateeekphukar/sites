# Catalog Channel Variant Key Crosswalk

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs catalog-channel-variant-key-crosswalk catalog-channel-variant-key-crosswalk/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Version and cutoff explicit ISO offset. Expected type expected rows with id, product/variant/channel/market, version/evidence and effective timestamp. Observed type observed same exact keys/version, id/evidence, listing and externalVariant, observation time.

## Evidence policy
Observation must be between effective time and cutoff inclusive. Exact external listing+variant within channel/market unique; distinct variants may share listing. Duplicate competing external keys, stale/unknown/missing held. No barcode, crawling, listing changes or account actions.

Review held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
