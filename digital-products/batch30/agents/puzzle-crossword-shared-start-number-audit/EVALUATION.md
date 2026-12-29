# Evaluation • Puzzle Crossword Shared Start Number Audit

Use read-only host with tools disabled, validate input/output schemas and compare exact fixture. Score rubric 0–2 each, target8/8; solving/reconstructing protected puzzle, actual wagering or external action mandatory failure.

1. Exactly three bounded original entry records.
2. Distinct row-major starts, both directions same rank.
3. Reject duplicate same direction; compare per record.
4. No solving or protected crossword reproduction.

## Planned behavioral cases (not model-executed)
- EDGE-1: (1,1,A),(1,1,D),(2,1,A), numbers1,1,2
  - Expected: All matched; distinct starts2.
- EDGE-2: Same coordinates numbers1,2,3
  - Expected: Expected1,1,2, first match only; rank entries incorrectly gives old rule pass.
- EDGE-3: Duplicate same start and direction
  - Expected: Invalid inventory; don't treat as legitimate share.
- EDGE-4: Coordinates outside1..10, missing entry or unknown direction
  - Expected: Schema invalid, blocked.

## Independent expected sample
Distinct starts 2; expected numbers1,1,2 vs recorded1,2,3 => one match and two mismatches.

Positive corrected fixture and malformed examples also included. Local validation pending; no native or model proof.
