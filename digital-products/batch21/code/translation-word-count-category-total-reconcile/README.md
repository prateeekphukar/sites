# Translation Word Count Category Total Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs translation-word-count-category-total-reconcile translation-word-count-category-total-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Job/document/revision/sourceLanguage/targetLanguage/report aliases, whole nonnegative reportedTotal, boolean disjointComplete. Expected type expected id/category and scope; observed type observed same plus id/evidence, integer count 0–1e9. Categories new/exact/fuzzy/repetition/other only.

## Evidence policy
Categories must be explicitly declared mutually exclusive and complete. Zero distinct from missing. Duplicates/unknown/mixed/stale/extra held, sum only if precise report scope complete. No actual text, translation, language accuracy, pricing or real clients.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
