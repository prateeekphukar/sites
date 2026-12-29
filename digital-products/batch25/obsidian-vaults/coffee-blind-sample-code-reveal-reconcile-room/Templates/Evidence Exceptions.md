---
kit_id: "coffee-blind-sample-code-reveal-reconcile-room"
status: draft
review_date:
---
# Evidence Exceptions

> [!info] Track independent evidence and chronology failures without replacing original records.

## Review context
- Synthetic session/key version:
- Explicit observation cutoff UTC:
- Source limits:
- No real sample or reveal action.

| logical_key_or_source_row | hold_reason | seal_evidence | blind_evidence | reveal_evidence | clarification_needed |
|---|---|---|---|---|---|
| | | | | | |


## Verification gate
- [ ] Known logical key missing admin stays held; partial missing key separate; blank ignored.
- [ ] Duplicate/conflicting code/sample or evidence remains held. Exact code match cannot override stale key, invalid timestamps, missing independent seal/blind evidence or premature reveal.
- [ ] Explicit unrevealed needs null reveal alias/time plus state evidence and closed round before cutoff; otherwise held.

## Synthetic counterexamples
- Exact alias match, reveal timestamp before round close: Hold chronology; previous one-to-one rule would pass.
- Exact alias match, seal timestamp later than blind entry: Hold chronology.
- Missing independent blind or seal evidence despite complete dates: Hold missing evidence.
- Explicit unrevealed with null reveal alias/time, closed round before cutoff and state evidence: Assessed unrevealed, not matched. Reveal fields nonnull or close after cutoff holds.
- Equal instants for seal/entry or close/reveal: Allowed if all evidence present and within cutoff.
- Duplicate revealed sample within round; same sample different round: Hold all same-round competing codes; cross-round exact reuse permitted.
- Stale version, malformed/future timestamps, unknown state/type: Hold; no timestamp inference.
- Known missing admin, partial key, blank row: Known held denominator; partial separate; blank ignored.

Unknowns / next evidence:
- 

## Links
- [[Templates/Baseline Scope and Keys|Baseline Scope and Keys]]
- [[Templates/Independent Observations|Independent Observations]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Home]]
