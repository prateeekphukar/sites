---
kit_id: "signage-cycle-phase-circular-distance-audit-room"
status: draft
review_date:
---
# Signage Cycle Phase Circular Distance Audit Worksheet

> [!info] Audit synthetic cycle phase wraparound distance and explicitly supplied bounded tolerance for two independently evidenced screen aliases.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- screen_a_alias:
- screen_b_alias:
- screen_a_evidence:
- screen_b_evidence:
- period:
- elapsed_a:
- elapsed_b:
- tolerance:
- claimed_phase_a:
- claimed_phase_b:
- claimed_circular_distance:
- claimed_within:

## Review fields
- phase_a:
- phase_b:
- raw_difference:
- circular_distance:
- within_tolerance:
- phase_a_delta:
- phase_b_delta:
- distance_delta:
- flag_matches:
- claims_match:

## Verification gate
- [ ] Require two explicit distinct nonblank screen aliases screen_a_alias and screen_b_alias; independently attached screen_a_evidence and screen_b_evidence must be nonblank, distinct from each other and not reuse the scope evidence alias. Both are synthetic record references only. Explicit period L, tolerance integer 0≤tolerance≤floor(L/2); values above this bound invalid, never clamped. JSON schema enforces supplied fields/types; distinctness and dependent half-period bound are mandatory pre-arithmetic semantic checks.
- [ ] Synthetic integer ms period>0≤1e9, explicit elapsed values≥0≤1e12 and nonnegative tolerance≤floor(period/2), independent claims phases/distance and explicit boolean flag. Scope/revision/unit ms/admin and unique evidence; no actual hardware/time sync, schedules, playback, audience or billing. Missing not zero; invalid metadata held.
- [ ] Phase A=elapsedA mod period, B same, each in [0,period). Raw difference=abs(A−B); circular=min(raw,period−raw), not raw difference. Within tolerance iff circular≤explicit tolerance inclusive. No actual synchronization or timing guarantee.
- [ ] Compare independent phases, circular distance and flag, signed computed−claimed deltas. Claims exact AND within tolerance required; accurate claim of beyond tolerance remains held. Report raw linear diagnostic separately.

## Counterexamples
- 60000, elapsed59500/500, tol1000: Phases59500/500, raw59000 circular1000, inclusive pass.
- Tolerance999, flag false correct: Claims exact but outside tolerance held.
- Elapsed equal or multiple periods: Phase same => distance0, not missing.
- Period0 or missing tolerance: Invalid, no default timing.

- Duplicate screen aliases or reused per-screen/scope evidence: held before calculation.
- Period60000 tolerance30001: invalid above half-period, never clamp.
- Odd period60001 tolerance30000 valid;30001 invalid.

## Links
- [[Templates/Signage Daypart Priority Partition Audit Worksheet|Signage Daypart Priority Partition Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
