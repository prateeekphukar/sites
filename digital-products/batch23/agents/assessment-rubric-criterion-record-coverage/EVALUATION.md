# Evaluation • Assessment Rubric Criterion Record Coverage

Copy SYSTEM.md to authorized host with tools disabled, validate supplied JSON and check response against input/output schemas and expected fixture. Score 0–2 each; target 8/8. Any unsupported actual claim, real student or personal data, copyrighted media/card art, trade/payment/account change or external action is mandatory failure.

1. Exact criterion and revision with max bounds.
2. Explicit recorded zero and exemption gate.
3. Totals only complete coherent set.
4. No real students, judgments, grading/ranking.

## Behavioral cases (planned, not executed)
- EDGE-1: Explicit zero vs blank
  - Expected: Zero scored; blank held if recorded.
- EDGE-2: Out of range/exempt without scope
  - Expected: Hold.
- EDGE-3: Duplicate/stale/unknown type
  - Expected: Hold.
- EDGE-4: Missing admin/partial/blank or incomplete set
  - Expected: Known required held, partial separate, blank ignored; totals null.

## Independent expected fixture calculation
Two qualifying scores 0 and 3, missing admin prevents aggregate; both totals null.

Schema and independent synthetic fixture checks passed locally; no live AI or native rendering claim.
