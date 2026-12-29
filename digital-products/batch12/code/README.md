# Batch 12 • Offline JS arithmetic and evidence review

Six original dependency-free Node.js CLI utilities. Each folder includes runnable module, synthetic input, independently authored exact expected output, user guide and original SVG workflow diagram. Keep shared files common.mjs, run.mjs, test.mjs beside kit folders.

- [Recipe yield proportion scale](recipe-yield-proportion-scale/README.md) — Recalculate explicit ingredient quantities by a ratio of comparable base and target yields, preserving ingredient units.
- [Kitchen batch observed yield variance](kitchen-batch-observed-yield-variance/README.md) — Compare one recorded planned yield to one uniquely evidenced as-of actual yield without inferring the cause of the difference.
- [Language scenario intent evidence](language-scenario-intent-evidence/README.md) — Organize explicitly assessed intent evidence for a particular versioned scenario and attempt, not general proficiency.
- [Language correction recurrence check](language-correction-recurrence-check/README.md) — Review independently assessed later context outcomes for a verified baseline correction and error key.
- [Knitting swatch gauge comparison](knitting-swatch-gauge-comparison/README.md) — Normalize separately recorded horizontal stitch and vertical row counts to the supplied target reference spans without fit or material recommendation.
- [Knitting section row progress reconcile](knitting-section-row-progress-reconcile/README.md) — Reconcile completed inclusive row ranges with one supplied required section row interval/version without reconstructing a knitting pattern.

## Run and verify

`node run.mjs recipe-yield-proportion-scale recipe-yield-proportion-scale/sample.json`

`node --test test.mjs`: 64 passed tests including six actual CLI complete fixture comparisons, invalid inputs, explicit zero vs unknown, same units/revisions, cutoff boundaries, overlaps and duplicate evidence. Original synthetic logic only; no external action, expert advice, proficiency assessment or protected recipe/pattern content.
