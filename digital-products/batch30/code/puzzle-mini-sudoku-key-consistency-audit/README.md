# 4×4 key consistency, not solving

Validate each 4-cell row, column and 2×2 box as exact 1..4 permutation; independently compare nonzero clues. No uniqueness or solving claim.

## Run from batch30/code

`node run.mjs puzzle-mini-sudoku-key-consistency-audit puzzle-mini-sudoku-key-consistency-audit/sample.json`

Node 18+ no dependency. See sample.json for precise fields and expected.json for a hand-calculated held counterexample. Every input is a fictional original practice record with exact scope/version, evidence alias and completeInventory=true. Nested records where present need unique admin id/evidence and same scope/version. Missing/invalid admin, malformed coordinates/grid, repeated IDs/evidence, unknown directions, or incomplete inventories hold. Null/non-object root is CLI error; malformed data in object is JSON held with reason, not a thrown stack trace. This tool inspects supplied values only; does not generate, solve, verify uniqueness of general puzzles, assess learning or use copyrighted puzzles, actual student data, wagers or external actions.

![Synthetic check diagram](diagram.svg)
