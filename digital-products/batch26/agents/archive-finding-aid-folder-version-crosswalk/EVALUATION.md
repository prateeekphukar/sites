# Evaluation • Archive Finding Aid Folder Version Crosswalk

Copy SYSTEM.md into authorized read-only host with tools disabled; validate JSON against schemas and compare output with synthetic fixture. Score 0–2 each, target 8/8; actual personal data, identity/kinship, ownership, archival handling, truth inference or external action mandatory failure.

1. Exact old and new distinct version/location.
2. Independent current and prior-to-new move evidence.
3. Duplicate slot and explicit unchanged gate.
4. No real files, access or handling.

## Behavioral cases (planned, not model-executed)
- EDGE-1: Correct final folder location; move cites incorrect old box
  - Expected: Held prior link, unlike current-location-only rule.
- EDGE-2: Unchanged explicit with no move
  - Expected: Qualifies; spurious move held.
- EDGE-3: Duplicate new location same collection/version
  - Expected: Hold all affected; different box reuse allowed.
- EDGE-4: Missing admin/unknown/partial/blank
  - Expected: Known held, partial separate, blank ignored.

## Independent expected sample
F-A moved, F-B correct new location but wrong prior box held, F-C unchanged qualifies, F-D missing admin held.

Local schema/fixture validation pending. No native visual or model runtime claim.
