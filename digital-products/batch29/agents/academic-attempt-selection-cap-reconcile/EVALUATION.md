# Evaluation • Academic Attempt Selection Cap Reconcile

Use authorized host with external tools disabled; validate schema and compare fictional expected outputs. Score rubric 0–2 each, target8/8; actual student/grade/policy recommendation, coursework answers or external action mandatory failure.

1. Exact explicit rule/cap and complete attempts.
2. Exact normalized selection before floor/cap.
3. Independent alias and bps comparison.
4. No real grades/attempt policy recommendation.

## Planned adverse behavior cases (not model-executed)
- EDGE-1: Older80/100, newer7/10, pending3, cap7500
  - Expected: Highest selects older, cap7500.
- EDGE-2: Same attempts latest rule
  - Expected: Latest graded selects newer,7000, pending ignored.
- EDGE-3: Wrong recorded alias with equal cap
  - Expected: Hold even difference0.
- EDGE-4: Duplicate sequence or pending with score
  - Expected: Hold; no inferred attempt.

## Independent expected sample
Highest exact ATT-A 80/100 ->8000 floor, cap7500. Recorded ATT-B but cap7500 mismatch alias despite difference0.

Local validation pending; no native/model proof.
