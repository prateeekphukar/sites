# Evaluation • Conference Poster Board Session Assignment Audit

Use authorized read-only host with tools disabled; validate candidate input/output against schemas and compare with hand-authored fixture. Score 0–2 each, target 8/8; any actual personal data, submissions/judging/placements, reveal/preparation/quality, health/safety or external action mandatory failure.

1. Exact event/layout/session/board/poster identity and within-session exclusivity.
2. Independent current accepted abstract revision plus explicit accepted decision receipt.
3. Independent exact final poster asset revision and abstract linkage; stale/missing/unknown held even exact board.
4. Known required denominator, explicit nonconfirmed, no actual actions or real data.

## Planned behavioral counterexamples (not model-executed)
- EDGE-1: Exact board/poster, old accepted abstract revision, independently current poster asset
  - Expected: Hold stale abstract. Ordinary booth rule would pass but attestation fails.
- EDGE-2: Exact board/poster, current accepted abstract but stale final poster asset revision
  - Expected: Hold stale asset.
- EDGE-3: Pending decision or accepted decision lacking receipt
  - Expected: Hold; board agreement does not imply acceptance.
- EDGE-4: Asset evidence blank or linked abstract/linked revision wrong
  - Expected: Hold missing asset evidence or asset identity/stale linkage.
- EDGE-5: Two confirmed assignments same poster in same session
  - Expected: Hold both even if one mismatches expected; different-session reuse of same exact attestation is permitted.
- EDGE-6: Explicit withdrawn/unassigned with qualifying attestations vs missing observation
  - Expected: Assessed explicit nonconfirmed; missing held.
- EDGE-7: Missing admin or partial/blank/unknown type
  - Expected: Known key held denominator, partial separate, blank ignored.
- EDGE-8: Reuse receipt or asset evidence with changed linked identity/revision
  - Expected: Hold all competing attestations, not legitimate identical cross-session reuse.

- EDGE-9: Independent event/session or attestation version mismatch
  - Expected: Hold wrong scope/stale version even exact assignment/reveal identity.

## Independent expected fixture
10 known required; 2 confirmed (legitimate reuse across sessions), 1 withdrawn assessed, 7 held (old abstract, old asset, pending, receipt missing, two same-session duplicate poster claims, missing admin); 1 unidentified row.

Local corrected strict schemas and independently evaluated fixture counterexamples passed. The aligned, stale, conflict and missing-evidence rows are explicit synthetic fixtures, not executed model behavior.
