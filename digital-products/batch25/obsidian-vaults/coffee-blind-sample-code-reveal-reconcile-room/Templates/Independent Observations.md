---
kit_id: "coffee-blind-sample-code-reveal-reconcile-room"
status: draft
review_date:
---
# Independent Observations

> [!info] Record each independent sealed key, blind entry, round close and observed reveal or unrevealed state. Use explicit UTC timestamps and evidence.

## Review context
- Synthetic session/key version:
- Explicit observation cutoff UTC:
- Source limits:
- No real sample or reveal action.

| observation_id | round | code | version | revealed_sample | state | seal_evidence | seal_utc | blind_evidence | blind_entry_utc | round_close_utc | reveal_evidence | reveal_utc | record_type | session_alias | sealed_key_version | blind_entry_key_version |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | | |


## Verification gate
- [ ] Independent observed session_alias, sealed_key_version and blind_entry_key_version must exactly match the declared session and key_version; stale versions or wrong/missing session held, never inferred from reveal version.
- [ ] Independent reveal observation type observation unique admin, exact session/round/code/version, explicit revealed/unrevealed state and reveal_evidence alias (for unrevealed separate observed state evidence, not a claim of revealing). Scan all identifiable revealed claims: same sample claimed by two codes within same round holds all affected, even if one alias mismatches or other evidence invalid; cross-round reuse allowed. Repeated code, duplicate/reused reveal evidence, stale or unknown type/state and extra/unlinked held.
- [ ] Require explicit separate seal_evidence and seal_utc for sealed pre-recorded key revision, blind_evidence and blind_entry_utc for independent blind entry, explicit round_close_utc, plus separately recorded reveal_evidence. All timestamps strict UTC ISO 8601 with trailing Z (YYYY-MM-DDTHH:MM:SSZ, valid calendar, no locale/offset inference); observation cutoff also strict. Null is missing, not zero/epoch. Do not invent chronology from aliases, row order or state. Seal and blind evidence aliases cannot be identical to reveal evidence aliases. Within a round, declared round_close values must agree among records with a supplied valid close; conflicts held. Reuse seal/entry evidence only as exactly identical attestation for the same key/round/version; competing references hold.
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
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
