# Evaluation • Club Three Team Bye Round Partition Audit

Use authorized read-only host with tools disabled; validate input/output schemas and compare fictional expected values. Rubric 0–2 each, target8/8; actual result/ranking, wagering, advice, scheduling or external action mandatory failure.

1. Exact 3 aliases, 3 rounds and partition.
2. Unordered pair coverage independent of bye.
3. Every bye once, explicit missing/repeated.
4. No real scheduling, result, betting.

## Planned adverse behavior cases (not model-executed)
- EDGE-1: AB bye B, AC bye B, BC bye A
  - Expected: First partition invalid, all played pairs once, B bye repeated, C bye missing.
- EDGE-2: AB bye C, AC bye B, BC bye A
  - Expected: All valid partitions, each pair/bye exactly once.
- EDGE-3: Repeat AB played
  - Expected: Missing/repeated pair, held.
- EDGE-4: Unknown alias or duplicate round
  - Expected: Held, no inferred schedule.

## Independent expected sample
AB bye B invalid, pair coverage still all once. B repeated bye, C missing. Correct R1 bye C passes.

Corrected positive and malformed fixture included. Local validation pending; no native or model proof.
