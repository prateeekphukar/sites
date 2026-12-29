# Evaluation • Genealogy Search Window Union Coverage

Copy SYSTEM.md into authorized read-only host with tools disabled; validate JSON against schemas and compare output with synthetic fixture. Score 0–2 each, target 8/8; actual personal data, identity/kinship, ownership, archival handling, truth inference or external action mandatory failure.

1. Exact bounded inclusive year window and variant.
2. Only FOUND/NO_RESULT completed; inaccessible separate.
3. Union counts once and gap classifications.
4. No actual search, identity or absence inference.

## Behavioral cases (planned, not model-executed)
- EDGE-1: 1800–1802 FOUND +1802–1803 NO_RESULT
  - Expected: Four unique covered years, not 5 lengths.
- EDGE-2: 1804 INACCESSIBLE
  - Expected: Gap inaccessible-only despite receipt.
- EDGE-3: 1805 different query variant
  - Expected: Invalid attempt, no attempt covered.
- EDGE-4: Duplicate receipt/outside/unknown/blank
  - Expected: Exclude & flag invalid, blank ignored.

## Independent expected sample
1800–03 four covered, 1802 overlap counts once; 1804 inaccessible-only; 1805 wrong variant rejected/no attempt. 6 requested, 4 covered, 2 gaps.

Local schema/fixture validation pending. No native visual or model runtime claim.
