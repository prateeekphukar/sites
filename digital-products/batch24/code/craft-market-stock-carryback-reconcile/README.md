# Craft Market Stock Carryback Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs craft-market-stock-carryback-reconcile craft-market-stock-carryback-reconcile/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Market/revision aliases. Expected type expected id/SKU exact scope, whole nonnegative opening/restock/closing counts, completeLog and zeroDispositions booleans. Type event has unique id/event/evidence, SKU and scope, sold/donated/damaged/other state and whole nonnegative count.

## Evidence policy
Opening + restock − recorded dispositions; only complete, coherent known evidence, zero affirmation when no events. Excess use or mismatch held. No actual sales, financial/tax or pricing advice or stock actions.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only; no actual names, addresses, patrons, content, personal data, account changes, construction/financial advice, or external action.
