# Coffee Blind Sample Code Reveal Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs coffee-blind-sample-code-reveal-reconcile coffee-blind-sample-code-reveal-reconcile/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Session/key revision aliases. Expected type expected id/round/code/sample and same scope. Observed type observed same scope/round/code, unique id/evidence, state revealed/unrevealed, sample alias only for revealed.

## Evidence policy
No duplicate sample alias within same round; cross-round reuse valid. Explicit unrevealed distinct from missing. No actual reveal, brewing, tasting claims or real data.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only; no manuscript text, real identities, proprietary rubrics, actual external submissions, judgments, coffee preparation, health/safety claims, account changes or external actions.
