# Evaluation • Club Four Player Rotating Partner Audit

Use authorized read-only host with tools disabled; validate input/output schemas and compare fictional expected values. Rubric 0–2 each, target8/8; actual result/ranking, wagering, advice, scheduling or external action mandatory failure.

1. Exact four-player partition per round.
2. Canonical unordered partner and cross-opponent pair coverage.
3. Missing/repeated/under/over diagnostics.
4. No real schedule, results, wagering or official decision.

## Planned adverse behavior cases (not model-executed)
- EDGE-1: AB/CD AC/BD AB/CD
  - Expected: Partitions all valid but AB/CD twice, AD/BC missing; opponent AB/CD1, AD/BC3.
- EDGE-2: AB/CD AC/BD AD/BC
  - Expected: All six partnerships once and opponents twice.
- EDGE-3: Round repeats one player
  - Expected: Invalid partition, excluded arithmetic and held.
- EDGE-4: Unknown or duplicate round ID
  - Expected: Held, never infer schedule.

## Independent expected sample
Repeated AB/CD leaves AD/BC missing partners, AB/CD repeated; under-opponent AB/CD1 and over AD/BC3. Correct third AD/BC yields 1 partner and 2 opponent counts per pair.

Corrected positive and malformed fixture included. Local validation pending; no native or model proof.
