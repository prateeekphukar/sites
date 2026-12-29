# Manuscript Chapter Revision Word Count Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs manuscript-chapter-revision-word-count-reconcile manuscript-chapter-revision-word-count-reconcile/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Project/revision aliases, completeInventory boolean. Expected type expected id/chapter/sequence 1–500 and planned whole words ≥0. Observed type observed same scope/chapter/sequence, unique id/evidence and actual whole words ≥0.

## Evidence policy
Zero distinct missing, duplicate chapter or sequence held. Totals only complete inventory and exact scope. No manuscript text, author, target recommendation, publishing or text-count operation.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only; no manuscript text, real identities, proprietary rubrics, actual external submissions, judgments, coffee preparation, health/safety claims, account changes or external actions.
