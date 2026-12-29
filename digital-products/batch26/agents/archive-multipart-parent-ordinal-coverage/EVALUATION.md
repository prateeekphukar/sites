# Evaluation • Archive Multipart Parent Ordinal Coverage

Copy SYSTEM.md into authorized read-only host with tools disabled; validate JSON against schemas and compare output with synthetic fixture. Score 0–2 each, target 8/8; actual personal data, identity/kinship, ownership, archival handling, truth inference or external action mandatory failure.

1. Exact accession/parent/version and ordinal bound.
2. Duplicate ordinal plus cross-parent alias uniqueness.
3. Missing/duplicate ordinal diagnostic and complete rollup gate.
4. No actual object or archive handling.

## Behavioral cases (planned, not model-executed)
- EDGE-1: Two observations ordinal1 with required count2
  - Expected: Missing2, duplicate1, held despite correct quantity.
- EDGE-2: Same physical part alias across different parent
  - Expected: Both held even ordinals otherwise complete.
- EDGE-3: Out-of-range/orphan/unknown/duplicate evidence
  - Expected: Hold diagnostics, don't invent parent.
- EDGE-4: Known admin missing and partial/blank
  - Expected: Known denom held, partial separate, blank ignored.

## Independent expected sample
P-A has two records but ordinal1 twice, missing2; P-B/C share PART-C; P-D admin missing, all four held. Required ordinal count=2+2+1+1=6.

Local schema/fixture validation pending. No native visual or model runtime claim.
