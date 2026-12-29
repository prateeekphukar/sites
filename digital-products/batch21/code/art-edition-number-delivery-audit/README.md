# Art Edition Number Delivery Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs art-edition-number-delivery-audit art-edition-number-delivery-audit/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Edition/revision aliases and positive edition size integer ≤1e9. Expected type expected id/number, exact scope and intended reserved/delivered. Observed type observed id/evidence/number, same scope and state reserved/delivered/void.

## Evidence policy
Numbers must be 1..size; explicit void differs from absent record. Duplicate/conflict/stale/missing/extra held; known expected number retained despite missing ID. No authenticity, valuation, rights, market or artwork claims.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
