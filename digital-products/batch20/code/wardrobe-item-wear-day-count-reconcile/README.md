# Wardrobe Item Wear Day Count Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs wardrobe-item-wear-day-count-reconcile wardrobe-item-wear-day-count-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Version and inclusive YYYY-MM-DD start/end. Expected type expected id/item/category/version/evidence, opening/closing integer 0–1e9, completeRecords boolean and zeroEvents true only if no wear rows. Wear rows type wear id/item/category/version/evidence and dated event.

## Evidence policy
At most one verified wear day per item/date; duplicate or conflicting day held. Missing/unknown/stale/extra held; complete required before calculated closing and difference. No actual people, photos, brands, financial or clothing advice.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
