# Wardrobe Outfit Item Availability Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs wardrobe-outfit-item-availability-audit wardrobe-outfit-item-availability-audit/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Outfit/version/date aliases (date YYYY-MM-DD). Expected type expected id/item/outfit/version and required/optional policy. Observed type observed same scope/item, id/evidence, exact date, state available/laundry/repair/unavailable.

## Evidence policy
Only explicit available counts toward required availability, other recorded state distinct from missing. Optional absent excluded, stale/date mismatch, duplicate/unlinked held. No styling, fit, photos, recommendations, shopping or care advice.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
