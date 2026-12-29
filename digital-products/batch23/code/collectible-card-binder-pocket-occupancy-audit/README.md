# Collectible Card Binder Pocket Occupancy Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs collectible-card-binder-pocket-occupancy-audit collectible-card-binder-pocket-occupancy-audit/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored; partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Collection/binder/revision aliases, positive integer pages and pockets per page. Expected type expected id, exact page/pocket integer and unique copy alias. Observed type observed same scope/coordinate, unique id/evidence, state occupied or empty, copy only if occupied.

## Evidence policy
Reject duplicate pocket and same copy in multiple pockets. Explicit empty differs from missing. No card art, real names, catalog, valuation, trading or market actions.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only, no personal data, copyrighted content, real school records, external calls or account changes.
