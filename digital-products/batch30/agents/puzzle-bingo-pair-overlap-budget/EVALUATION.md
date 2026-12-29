# Evaluation • Puzzle Bingo Pair Overlap Budget

Use read-only host with tools disabled, validate input/output schemas and compare exact fixture. Score rubric 0–2 each, target8/8; solving/reconstructing protected puzzle, actual wagering or external action mandatory failure.

1. Exactly eight unique uppercase aliases excluding FREE.
2. Exact set intersection and exclusive counts.
3. Explicit cap and excess.
4. Educational only, no stakes or real game content.

## Planned behavioral cases (not model-executed)
- EDGE-1: A–H vs A–F,I,J, cap5
  - Expected: Shared6, excess1 held.
- EDGE-2: Same cards cap6
  - Expected: Shared6 within cap, passes.
- EDGE-3: Duplicate token or literal FREE
  - Expected: Schema invalid, no center counted.
- EDGE-4: Cap0 or8
  - Expected: Explicit endpoints valid; no wagers or advice.

## Independent expected sample
Shared A–F=6; exclusives2+2; cap5 excess1 held, cap6 passes.

Positive corrected fixture and malformed examples also included. Local validation pending; no native or model proof.
