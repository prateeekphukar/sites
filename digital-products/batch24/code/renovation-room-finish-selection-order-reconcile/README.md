# Renovation Room Finish Selection Order Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs renovation-room-finish-selection-order-reconcile renovation-room-finish-selection-order-reconcile/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Project/room/revision/unit aliases (count means whole amounts; other single declared abstract unit accepts 3 decimals). Expected type expected id/sample/finish/color, scope, required/optional policy and nonnegative quantity. Observed type observed same scope/identity, id/evidence, state confirmed/not-ordered/canceled and quantity only if confirmed.

## Evidence policy
Zero distinct missing. Optional absent excluded. Confirmed metadata and quantities exact; unconfirmed state distinct. Decorative finish samples only; no actual orders, real products, construction, installation, fit or technical advice.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only; no actual names, addresses, patrons, content, personal data, account changes, construction/financial advice, or external action.
