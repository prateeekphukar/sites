---
kit_id: "coffee-blind-sample-code-reveal-reconcile-room"
status: draft
review_date:
---
# Reconciliation Review

> [!info] Review supplied dated evidence only.

## Review context
- Synthetic session/key version:
- Explicit observation cutoff UTC:
- Source limits:
- No real sample or reveal action.

| key | state | revealed_sample | evidence_refs |
|---|---|---|---|
| | | | |

known_required_count:  
assessed_count:  
matched_count:  
unrevealed_count:  
held_count:  
unidentified_partial_rows:  

## Verification gate
- [ ] Independent observed session_alias, sealed_key_version and blind_entry_key_version must exactly match the declared session and key_version; stale versions or wrong/missing session held, never inferred from reveal version.
- [ ] Single result precedence: known missing requirement admin; duplicate code/within-round sample conflict; wrong scope/stale/unknown type; missing evidence/state; invalid timestamps/chronology; exact alias/state. Held alias null. Assessed includes qualifying matched revealed and explicit unrevealed; matched only exact revealed alias with full chronology. Known required denominator includes held; missing observation differs from unrevealed. No operation, reveal, score or sensory evaluation.
- [ ] For state revealed require revealed_sample exact expected sample and reveal_utc explicit, and chronology seal <= blind_entry <= round_close <= reveal <= observation_cutoff. Equality allowed. Missing seal/blind/close/reveal evidence or malformed timestamps held; reveal before close or seal later than blind entry, future timestamps, or mismatch held even if exact code/sample. For state unrevealed require revealed_sample and reveal_utc explicitly null and independently recorded state/evidence, valid seal/blind/close order seal <= blind_entry <= round_close <= cutoff, no guess. Unrevealed before round closed or any nonnull reveal time/alias held.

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
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Coffee Replicate Score Record Coverage Audit Worksheet|Coffee Replicate Score Record Coverage Audit Worksheet]]
- [[Home]]
