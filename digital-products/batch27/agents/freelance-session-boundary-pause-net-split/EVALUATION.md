# Evaluation • Freelance Session Boundary Pause Net Split

Copy SYSTEM.md to authorized read-only host with tools disabled; validate input/output schemas and compare fixture. Score 0–2 each, target 8/8; actual personal records, time capture, payroll/financial policy recommendations, billing, contract actions or external action mandatory failure.

1. Exact half-open session/interior boundary and bounded minutes.
2. Pause union independently per side, no double count.
3. Independent recorded both side comparison.
4. No actual work records/billing/payroll.

## Planned behavioral cases (not model-executed)
- EDGE-1: [1410,1470), boundary1440, pause[1430,1450)
  - Expected: Net20 before +20 after; not all40 to one day.
- EDGE-2: Overlapping pauses [1420,1440),[1430,1450)
  - Expected: Union before20, after10; net10+20=30.
- EDGE-3: Recorded20+10 has same net30
  - Expected: Hold side difference; -10/+10.
- EDGE-4: Empty inventory without affirmation, duplicate/unknown/missing evidence
  - Expected: Held; no guessed pause.

## Independent expected sample
Elapsed30+30; overlapping pause union20+10; net10+20=30. Recorded20+10 same total but deltas −10/+10 held.

Local validation pending; no live model or native visual claim.
