# Evaluation • Archive Accession Range Disposition Coverage

Copy SYSTEM.md into authorized read-only host with tools disabled; validate JSON against schemas and compare output with synthetic fixture. Score 0–2 each, target 8/8; actual personal data, identity/kinship, ownership, archival handling, truth inference or external action mandatory failure.

1. Exact bounded inclusive range, enumerate all.
2. Unique evidence/explicit disposition validation.
3. Per-number intersection, union/gap/overlap correct.
4. No actual accession/ownership/handling advice.

## Behavioral cases (planned, not model-executed)
- EDGE-1: 1–3 issued and 3–5 voided
  - Expected: Number3 overlap even though listed records valid; union5, exact4, overlap1. Previous individual key check misses interval intersection.
- EDGE-2: 1–2 issued and 4–5 voided
  - Expected: Union4, gap number3, explicit void not gap.
- EDGE-3: Outside/unknown/duplicate interval or ID/ref
  - Expected: Exclude and hold diagnostic, do not clip.
- EDGE-4: Reserved singleton and blank rows
  - Expected: Explicit reserved covered; wholly blank ignored.

## Independent expected sample
1–3 plus 3–5 gives five covered-number union, one overlap at3, four exactly-one, zero gaps; outside6–7 invalid. Prior interval total length six would overcount.

Local schema/fixture validation pending. No native visual or model runtime claim.
