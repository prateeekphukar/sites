# Coffee blind sample code reveal reconcile

![Original flow](diagram.svg)

Run `node run.mjs coffee-blind-sample-code-reveal-reconcile coffee-blind-sample-code-reveal-reconcile/sample.json` and `node --test test.mjs` from code. Independent expected.json provided. Node.js 18+, dependency free, JSON ≤1 MB and arrays ≤500. Synthetic metadata only.

## Contract
Session/key revision and cutoff explicit UTC timestamp ending Z. Expected type expected: id, round, code, sample alias, scope, sealEvidence, sealTime and roundClose (explicit UTC Z). Each round has one coherent seal/time/close record; aliases can be reused only for identical revision/time. Observed type observed: id/evidence, exact session/revision/round/code, state revealed/unrevealed, independent blindEvidence and blindTime. A revealed observation has sample, revealEvidence and revealTime. An unrevealed observation has no revealed sample, reveal timestamp or reveal evidence (blank/null/absent); recorded state evidence still required.

## Review policy
One-to-one expected and observed sample/code per round; across rounds reuse allowed. Seal ≤ blind entry ≤ round close ≤ reveal ≤ cutoff, all explicit UTC (equal instants allowed). Explicit unrevealed still requires the closed round within cutoff, coherent seal and blind entry, and state evidence. Any premature reveal, later seal, missing/duplicated/cross-role evidence, conflicting round seal/close, stale scope or wrong alias is held even if code/sample exactly match. Known denominator retained; unclassified extras hold aggregate status. No actual reveals, preparation or sensory evaluation, ratings, health/safety advice, private data or external actions.
