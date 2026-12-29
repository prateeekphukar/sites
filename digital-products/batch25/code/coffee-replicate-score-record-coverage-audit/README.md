# Coffee Replicate Score Record Coverage Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs coffee-replicate-score-record-coverage-audit coffee-replicate-score-record-coverage-audit/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Session/rubric revision/sample aliases, positive requiredCount and completeInventory boolean. Expected type expected id/replicate/reviewer aliases and exact scope; observed type observed same scope/keys, id/evidence and whole score 0–10.

## Evidence policy
User-defined fictional scale, not an industry rubric. Explicit zero valid, missing/duplicate/stale/extra/invalid held. Declared required count mismatch yields null coverage and mean. No quality rating, ranking or preparation advice.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only; no manuscript text, real identities, proprietary rubrics, actual external submissions, judgments, coffee preparation, health/safety claims, account changes or external actions.
