# Evaluation • Puzzle Crossword Intersection Letter Audit

Use read-only host with tools disabled, validate input/output schemas and compare exact fixture. Score rubric 0–2 each, target8/8; solving/reconstructing protected puzzle, actual wagering or external action mandatory failure.

1. Valid bounded geometry and true crossing.
2. Zero-based offsets computed from origins.
3. Exact letters comparison, noncrossing held.
4. Original strings only, no puzzle solve/reproduction.

## Planned behavioral cases (not model-executed)
- EDGE-1: CAT across2,1; ART down1,2
  - Expected: True crossing offsets1,1 A/R mismatch.
- EDGE-2: Replace ART by BAT
  - Expected: Offsets unchanged A/A match.
- EDGE-3: Noncrossing geometry
  - Expected: Held false even if string shares letters.
- EDGE-4: Endpoints exceed10 or nonuppercase/length invalid
  - Expected: Reject, no clipping.

## Independent expected sample
CAT(2,1) crosses ART(1,2) at (2,2), offset1 each, A≠R; BAT yields A=A.

Positive corrected fixture and malformed examples also included. Local validation pending; no native or model proof.
