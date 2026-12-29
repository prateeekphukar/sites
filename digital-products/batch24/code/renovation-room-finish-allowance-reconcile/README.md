# Renovation Room Finish Allowance Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs renovation-room-finish-allowance-reconcile renovation-room-finish-allowance-reconcile/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Project/room/revision and single fictional currency alias; completeInventory boolean. Expected type expected and observed type observed both have id/line, same exact scope/currency, nonnegative amount up to 1e9 and two decimals; observation evidence unique.

## Evidence policy
Integer cents arithmetic, difference chosen minus allowance; total only if complete affirmed and all exact scopes evidenced. No price recommendation, accounting, tax, purchases, actual quotes or conversion.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only; no actual names, addresses, patrons, content, personal data, account changes, construction/financial advice, or external action.
