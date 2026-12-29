# Peedeefff n8n library — Batch 25

Six original, inactive manual synthetic evidence-review starters for manuscript record metadata, event conference records and fictional tasting alias/count metadata. No actual content, people, judging, preparation, quality claims or external actions.

- [Manuscript chapter revision word count reconcile](manuscript-chapter-revision-word-count-reconcile/README.md)
- [Manuscript cross-reference target coverage audit](manuscript-cross-reference-target-coverage-audit/README.md)
- [Conference abstract revision decision evidence](conference-abstract-version-decision-evidence-reconcile/README.md)
- [Conference poster board session assignment audit](conference-poster-board-session-assignment-audit/README.md)
- [Fictional blind sample code reveal reconcile](coffee-blind-sample-code-reveal-reconcile/README.md)
- [Fictional replicate score record coverage audit](coffee-replicate-score-record-coverage-audit/README.md)

All use built-in Manual Trigger v1 and two Code v2 nodes. Run `node --test test-workflows.cjs` to execute offline embedded logic and topology tests. Native import and runtime not verified.


**Local QA:** 23/23 actual offline embedded logic and topology tests passed; native import/runtime unverified.

Corrective update (same IDs, no new products): poster assignment now also checks independently supplied current accepted abstract revision and linked final poster asset evidence; blind code reveal now checks explicit seal, blind-entry, round-close and reveal UTC chronology. The regression suite includes the previous embedded rule as test-only oracle for exact matches that now correctly hold. No native activation or actual assignment/reveal.
