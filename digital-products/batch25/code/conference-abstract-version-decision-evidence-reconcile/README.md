# Conference Abstract Version Decision Evidence Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs conference-abstract-version-decision-evidence-reconcile conference-abstract-version-decision-evidence-reconcile/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Event/track aliases. Expected type expected id/abstract/current revision and same scope. Observed type observed same scope/key/revision, unique id/evidence, state accepted/declined/pending; unique receipt only for accepted/declined.

## Evidence policy
Pending explicit distinct from missing; missing or duplicate final receipt and stale revision held. No submissions, actual judging, eligibility decisions or communications.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only; no manuscript text, real identities, proprietary rubrics, actual external submissions, judgments, coffee preparation, health/safety claims, account changes or external actions.
