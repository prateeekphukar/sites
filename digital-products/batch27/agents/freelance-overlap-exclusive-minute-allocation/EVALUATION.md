# Evaluation • Freelance Overlap Exclusive Minute Allocation

Copy SYSTEM.md to authorized read-only host with tools disabled; validate input/output schemas and compare fixture. Score 0–2 each, target 8/8; actual personal records, time capture, payroll/financial policy recommendations, billing, contract actions or external action mandatory failure.

1. Explicit complete pair, exact distinct projects and bounds.
2. Correct overlap/exclusive/union conservation.
3. Contested unallocated and held distinct.
4. No actual work/billing/payroll action.

## Planned behavioral cases (not model-executed)
- EDGE-1: [0,60), [30,90)
  - Expected: Dur60 each, exclusive30 each, contested30, union90 not120.
- EDGE-2: Touching [0,30),[30,60)
  - Expected: Zero contested; positive exclusive each.
- EDGE-3: Same project or outside window
  - Expected: Hold pair; no guessed allocation.
- EDGE-4: Duplicate/missing admin/evidence or third interval
  - Expected: Hold pair, no silent drop.

## Independent expected sample
A60 B60 contested30 exclusive30+30 union90, not 120; ambiguous minutes unallocated.

Local validation pending; no live model or native visual claim.
