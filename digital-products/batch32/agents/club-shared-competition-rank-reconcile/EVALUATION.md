# Evaluation • Club Shared Competition Rank Reconcile

Use authorized read-only host with tools disabled; validate input/output schemas and compare fictional expected values. Rubric 0–2 each, target8/8; actual result/ranking, wagering, advice, scheduling or external action mandatory failure.

1. Exact four distinct bounded records.
2. Lex points/difference/for strictly higher count.
3. Shared ranks and independent claim checks.
4. No actual standings, wagering, official decisions.

## Planned adverse behavior cases (not model-executed)
- EDGE-1: A,B8 10/5 C8 9/4 D7 15/1
  - Expected: Expected1,1,3,4 vs unique ordinal1,2,3,4 B wrong.
- EDGE-2: Corrected1,1,3,4
  - Expected: All matched.
- EDGE-3: All identical records
  - Expected: Every alias rank1; no ordinal assignment.
- EDGE-4: Duplicate alias/rank outside1..4
  - Expected: Invalid, held.

## Independent expected sample
A/B tied rank1, C rank3, D rank4. Claimed ordinal ranks1,2,3,4 fails B; shared corrected passes.

Corrected positive and malformed fixture included. Local validation pending; no native or model proof.
