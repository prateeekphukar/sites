# Batch 11 • Offline practical record-review JS utilities

Six original dependency-free Node.js command-line review tools. Keep common.mjs, run.mjs and test.mjs beside the kit folders. Each includes source, synthetic sample, independently authored exact expected output, detailed user guide and original SVG schematic.

- [Seed batch emergence observation](seed-batch-emergence-observation/README.md) — Record a dated cumulative emergence count against a known planting count and explicit cutoff without adding repeated observations together.
- [Seedling stage quantity reconcile](seedling-stage-quantity-reconcile/README.md) — Compare a stage-count opening ledger, evidenced transfers/losses and a cutoff-date snapshot while explicitly preserving quantity splits.
- [Pet-sitter routine task evidence](pet-sitter-routine-task-evidence/README.md) — Review completion records for supplied owner-defined nonmedical tasks in explicit care windows; no medical or care decisions.
- [Pet-sitter supply handoff readiness](pet-sitter-supply-handoff-readiness/README.md) — Compare owner-listed nonmedical supplies with specifically logged received quantities before a defined care window using supplied units and evidence.
- [Workshop consumable kit allocation](workshop-consumable-kit-allocation/README.md) — Review paper-craft group consumable allocation quantities against per-kit requirements and shared stock pools, without reserving or purchasing any supplies.
- [Workshop kit component completeness](workshop-kit-component-completeness/README.md) — Review individually assembled paper-craft kits against their exact supplied BOM revision, distinct from forward stock allocation.

## Usage and QA

`node run.mjs seed-batch-emergence-observation seed-batch-emergence-observation/sample.json`

`node --test test.mjs` — 63 passing tests, including six actual CLI exact sample comparisons, malformed inputs, duplicated/unknown evidence, time boundaries, count conservation, stock overallocations and zero-denominator cases. No live data, no external actions or recommendations; synthetic review logic only. Other formats can use different record schemas, see individual guides.
