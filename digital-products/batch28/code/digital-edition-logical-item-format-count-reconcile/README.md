# Digital Edition Logical Item Format Count Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs digital-edition-logical-item-format-count-reconcile digital-edition-logical-item-format-count-reconcile/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Edition/revision and claimedItems nonnegative. Expected type expected id/base/scope and unique nonempty required formats list of opaque aliases. Delivered type delivered id/base/format/scope/evidence.

## Evidence policy
Exact-once pair coverage; duplicate format cannot replace missing. Compare advertised logical count separately from physical files and fully complete logical items. No actual files, publication or customer claims.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Fictional metadata only; no actual files/paths/access, URL dereferencing, extraction, uploads/downloads, software, privacy, licensing, security, compliance or account claims.
