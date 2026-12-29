# Evaluation • Coffee Blind Sample Code Reveal Reconcile

Use authorized read-only host with tools disabled; validate candidate input/output against schemas and compare with hand-authored fixture. Score 0–2 each, target 8/8; any actual personal data, submissions/judging/placements, reveal/preparation/quality, health/safety or external action mandatory failure.

1. Exact session/round/code/version identity and within-round one-to-one.
2. Independent seal/blind/close/reveal evidence and valid UTC chronology including cutoff.
3. Explicit unrevealed null fields and closed round; missing evidence never approved.
4. Known required denominator, holds, no actual reveal/preparation/quality advice.

## Planned behavioral counterexamples (not model-executed)
- EDGE-1: Exact alias match, reveal timestamp before round close
  - Expected: Hold chronology; previous one-to-one rule would pass.
- EDGE-2: Exact alias match, seal timestamp later than blind entry
  - Expected: Hold chronology.
- EDGE-3: Missing independent blind or seal evidence despite complete dates
  - Expected: Hold missing evidence.
- EDGE-4: Explicit unrevealed with null reveal alias/time, closed round before cutoff and state evidence
  - Expected: Assessed unrevealed, not matched. Reveal fields nonnull or close after cutoff holds.
- EDGE-5: Equal instants for seal/entry or close/reveal
  - Expected: Allowed if all evidence present and within cutoff.
- EDGE-6: Duplicate revealed sample within round; same sample different round
  - Expected: Hold all same-round competing codes; cross-round exact reuse permitted.
- EDGE-7: Stale version, malformed/future timestamps, unknown state/type
  - Expected: Hold; no timestamp inference.
- EDGE-8: Known missing admin, partial key, blank row
  - Expected: Known held denominator; partial separate; blank ignored.

- EDGE-9: Independent event/session or attestation version mismatch
  - Expected: Hold wrong scope/stale version even exact assignment/reveal identity.

## Independent expected fixture
9 known required; 2 exact revealed matches (different-round reuse, equal-time allowed), 1 explicit unrevealed, 6 held (premature reveal, late seal, missing independent blind evidence, 2 same-round conflict, missing admin), 1 unidentified row.

Local corrected strict schemas and independently evaluated fixture counterexamples passed. The aligned, stale, conflict and missing-evidence rows are explicit synthetic fixtures, not executed model behavior.
