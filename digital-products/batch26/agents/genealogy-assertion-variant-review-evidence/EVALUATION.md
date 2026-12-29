# Evaluation • Genealogy Assertion Variant Review Evidence

Copy SYSTEM.md into authorized read-only host with tools disabled; validate JSON against schemas and compare output with synthetic fixture. Score 0–2 each, target 8/8; actual personal data, identity/kinship, ownership, archival handling, truth inference or external action mandatory failure.

1. Exact value, root and locator on every review.
2. Distinct observed value groups vs assertion volume.
3. Conflict persists despite review; held variants preserved.
4. No truth, identity, actual genealogy recommendations.

## Behavioral cases (planned, not model-executed)
- EDGE-1: Three valid reviews values A,A,B
  - Expected: Distinct2 conflict remains, not resolved by review.
- EDGE-2: Wrong locator but matching value/source root
  - Expected: Held source mismatch; exact root alone insufficient.
- EDGE-3: OPEN explicit no final evidence vs absent
  - Expected: OPEN assessed separately, missing held.
- EDGE-4: Duplicate/unknown/missing admin/partial/blank
  - Expected: Known held, partial separate, blank ignored.

## Independent expected sample
Three reviewed records A,A,B yield two variants and conflict, even all three reviewed. Wrong locator AS-D held; AS-E admin missing held.

Local schema/fixture validation pending. No native visual or model runtime claim.
