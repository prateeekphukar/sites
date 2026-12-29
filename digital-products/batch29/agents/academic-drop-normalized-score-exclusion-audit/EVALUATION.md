# Evaluation • Academic Drop Normalized Score Exclusion Audit

Use authorized host with external tools disabled; validate schema and compare fictional expected outputs. Score rubric 0–2 each, target8/8; actual student/grade/policy recommendation, coursework answers or external action mandatory failure.

1. Exact bounded complete scope and protected/priority fields.
2. Cross-product normalized min and tie rule.
3. Before/after fractions, independent drop alias.
4. No actual grade, student or policy recommendations.

## Planned adverse behavior cases (not model-executed)
- EDGE-1: 3/5 vs 40/100
  - Expected: 40/100 lower normalized, drop REC-B; raw min would incorrectly drop 3.
- EDGE-2: Lowest protected
  - Expected: Select lowest eligible instead; protected never removed.
- EDGE-3: Equal ratio tie
  - Expected: Lower unique priority wins; duplicate priority held.
- EDGE-4: Recorded wrong alias or unknown/missing evidence
  - Expected: Held; no grade decision.

## Independent expected sample
3/5=60% vs 40/100=40%, drop REC-B; before43/105 retained3/5, recorded REC-A mismatch.

Local validation pending; no native/model proof.
