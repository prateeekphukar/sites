# Evaluation • Club Semifinal Final Participant Provenance

Use authorized read-only host with tools disabled; validate input/output schemas and compare fictional expected values. Rubric 0–2 each, target8/8; actual result/ranking, wagering, advice, scheduling or external action mandatory failure.

1. Exact four aliases and correct semifinal pair provenance.
2. Unequal score greater alias mapping, ties unresolved.
3. Final slots independently compare source winner.
4. No official decision, scheduling, wagers.

## Planned adverse behavior cases (not model-executed)
- EDGE-1: A>B2–1, D>C3–0, final A,C
  - Expected: Semifinal winners A,D, slot2 wrong.
- EDGE-2: Same scores final A,D
  - Expected: Both exact provenances.
- EDGE-3: Tie or missing result
  - Expected: Unresolved, no inferred winner or tiebreak.
- EDGE-4: Wrong pair or duplicate alias
  - Expected: Invalid inventory, held.

## Independent expected sample
A wins semi1, D wins semi2; claimed A,C wrong slot2; corrected A,D passes synthetic provenance.

Corrected positive and malformed fixture included. Local validation pending; no native or model proof.
