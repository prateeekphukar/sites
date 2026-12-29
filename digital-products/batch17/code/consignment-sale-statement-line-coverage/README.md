# Consignment Sale Statement Line Coverage

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs consignment-sale-statement-line-coverage consignment-sale-statement-line-coverage/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Version, period alias, explicit-offset half-open start/end timestamps and one declared currency. Expected type expected and recorded type line contain distinct id/evidence, sale/item/owner/venue aliases, version/period, currency, timestamp, nonnegative integer minor-unit amount.

## Evidence policy
Only complete exact matches count; duplicates, missing keys, wrong time/currency/version or unequal amount held; matched totals and explicitly compared differences grouped by venue/currency, never mixed. No commissions, payouts, tax or payments.

Review all held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected artwork or content, credentials, external calls or account changes.
