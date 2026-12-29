# Synthetic Example

All supplied values fictitious; not real playback, schedules or monitoring.

## Signage Cycle Phase Circular Distance Audit

### Mandatory metadata gate
Require two explicit distinct nonblank screen aliases screen_a_alias and screen_b_alias; independently attached screen_a_evidence and screen_b_evidence must be nonblank, distinct from each other and not reuse the scope evidence alias. Both are synthetic record references only. Explicit period L, tolerance integer 0≤tolerance≤floor(L/2); values above this bound invalid, never clamped. JSON schema enforces supplied fields/types; distinctness and dependent half-period bound are mandatory pre-arithmetic semantic checks.

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "ms",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "period": 60000,
  "elapsed_a": 59500,
  "elapsed_b": 500,
  "tolerance": 1000,
  "claimed_phase_a": 59500,
  "claimed_phase_b": 500,
  "claimed_circular_distance": 1000,
  "claimed_within": true,
  "screen_a_alias": "SCREEN-A",
  "screen_b_alias": "SCREEN-B",
  "screen_a_evidence": "SCREEN-EV-A",
  "screen_b_evidence": "SCREEN-EV-B"
}
```

### Expected review
Phase59500 vs500 raw59000 wrap distance1000; tolerance1000 passes, tolerance999 hold even correctly claimed false.

```json
{
  "status": "ready",
  "summary": "Phase59500 vs500 raw59000 wrap distance1000; tolerance1000 passes, tolerance999 hold even correctly claimed false.",
  "limitations": [
    "Synthetic signage arithmetic only. No actual hardware access, live schedule, audience monitoring, advertisements, billing, media or playback actions."
  ],
  "needs_user_approval": false,
  "findings": [],
  "phase_a": 59500,
  "phase_b": 500,
  "raw_difference": 59000,
  "circular_distance": 1000,
  "within_tolerance": true,
  "phase_a_delta": 0,
  "phase_b_delta": 0,
  "distance_delta": 0,
  "flag_matches": true,
  "claims_match": true
}
```

### Alternate boundary
```json
{
  "name": "alternate_boundary_or_corrected",
  "input": {
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "unit": "ms",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "period": 60000,
    "elapsed_a": 59500,
    "elapsed_b": 500,
    "tolerance": 999,
    "claimed_phase_a": 59500,
    "claimed_phase_b": 500,
    "claimed_circular_distance": 1000,
    "claimed_within": false,
    "screen_a_alias": "SCREEN-A",
    "screen_b_alias": "SCREEN-B",
    "screen_a_evidence": "SCREEN-EV-A",
    "screen_b_evidence": "SCREEN-EV-B"
  },
  "expected_output": {
    "status": "needs_information",
    "summary": "Alternate synthetic arithmetic/example; see explicit calculated and claim fields.",
    "limitations": [
      "Synthetic signage arithmetic only. No actual hardware access, live schedule, audience monitoring, advertisements, billing, media or playback actions."
    ],
    "needs_user_approval": false,
    "findings": [
      {
        "category": "arithmetic_or_condition_mismatch",
        "source_key": "scope",
        "evidence": "Alternate synthetic arithmetic/example; see explicit calculated and claim fields.",
        "needed_clarification": "Review supplied fictional metadata without any actual device or schedule action."
      }
    ],
    "phase_a": 59500,
    "phase_b": 500,
    "raw_difference": 59000,
    "circular_distance": 1000,
    "within_tolerance": false,
    "phase_a_delta": 0,
    "phase_b_delta": 0,
    "distance_delta": 0,
    "flag_matches": true,
    "claims_match": true
  }
}
```

### Cross-field semantic counterexamples
These structurally supplied cases fail independent identity/evidence or half-period bounds. Expected blocked before arithmetic; no phase, distance or tolerance claim inferred.

- duplicate_screen_alias: {"scope_alias":"DEMO-A","revision":"V1","unit":"ms","admin_id":"ADMIN-A","evidence":"EV-A","period":60000,"elapsed_a":59500,"elapsed_b":500,"tolerance":1000,"claimed_phase_a":59500,"claimed_phase_b":500,"claimed_circular_distance":1000,"claimed_within":true,"screen_a_alias":"SCREEN-A","screen_b_alias":"SCREEN-A","screen_a_evidence":"SCREEN-EV-A","screen_b_evidence":"SCREEN-EV-B"}
- duplicate_per_screen_evidence: {"scope_alias":"DEMO-A","revision":"V1","unit":"ms","admin_id":"ADMIN-A","evidence":"EV-A","period":60000,"elapsed_a":59500,"elapsed_b":500,"tolerance":1000,"claimed_phase_a":59500,"claimed_phase_b":500,"claimed_circular_distance":1000,"claimed_within":true,"screen_a_alias":"SCREEN-A","screen_b_alias":"SCREEN-B","screen_a_evidence":"SCREEN-EV-A","screen_b_evidence":"SCREEN-EV-A"}
- per_screen_evidence_reuses_scope_reference: {"scope_alias":"DEMO-A","revision":"V1","unit":"ms","admin_id":"ADMIN-A","evidence":"EV-A","period":60000,"elapsed_a":59500,"elapsed_b":500,"tolerance":1000,"claimed_phase_a":59500,"claimed_phase_b":500,"claimed_circular_distance":1000,"claimed_within":true,"screen_a_alias":"SCREEN-A","screen_b_alias":"SCREEN-B","screen_a_evidence":"SCREEN-EV-A","screen_b_evidence":"EV-A"}
- excessive_tolerance_beyond_half_period: {"scope_alias":"DEMO-A","revision":"V1","unit":"ms","admin_id":"ADMIN-A","evidence":"EV-A","period":60000,"elapsed_a":59500,"elapsed_b":500,"tolerance":30001,"claimed_phase_a":59500,"claimed_phase_b":500,"claimed_circular_distance":1000,"claimed_within":true,"screen_a_alias":"SCREEN-A","screen_b_alias":"SCREEN-B","screen_a_evidence":"SCREEN-EV-A","screen_b_evidence":"SCREEN-EV-B"}

## Signage Daypart Priority Partition Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "s",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "length": 120,
  "baseline_alias": "A",
  "overrides": [
    {
      "alias": "B",
      "start": 20,
      "end": 80,
      "priority": 2,
      "evidence": "OE1"
    },
    {
      "alias": "C",
      "start": 50,
      "end": 100,
      "priority": 1,
      "evidence": "OE2"
    }
  ],
  "claimed_baseline": 40,
  "claimed_b": 60,
  "claimed_c": 20,
  "claimed_tie": 0,
  "claimed_total": 120
}
```

### Expected review
Higher B priority yields40/60/20/0 and total120. Equal priorities exact40/30/20/30 claims still held due tie.

```json
{
  "status": "ready",
  "summary": "Higher B priority yields40/60/20/0 and total120. Equal priorities exact40/30/20/30 claims still held due tie.",
  "limitations": [
    "Synthetic signage arithmetic only. No actual hardware access, live schedule, audience monitoring, advertisements, billing, media or playback actions."
  ],
  "needs_user_approval": false,
  "findings": [],
  "baseline_duration": 40,
  "first_override_duration": 60,
  "second_override_duration": 20,
  "unresolved_tie_duration": 0,
  "partition_total": 120,
  "claim_deltas": {
    "baseline": 0,
    "first": 0,
    "second": 0,
    "tie": 0,
    "total": 0
  },
  "claims_match": true,
  "priority_resolved": true
}
```

### Alternate boundary or corrected input
```json
{
  "name": "alternate_boundary_or_corrected",
  "input": {
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "unit": "s",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "length": 120,
    "baseline_alias": "A",
    "overrides": [
      {
        "alias": "B",
        "start": 20,
        "end": 80,
        "priority": 1,
        "evidence": "OE1"
      },
      {
        "alias": "C",
        "start": 50,
        "end": 100,
        "priority": 1,
        "evidence": "OE2"
      }
    ],
    "claimed_baseline": 40,
    "claimed_b": 30,
    "claimed_c": 20,
    "claimed_tie": 30,
    "claimed_total": 120
  },
  "expected_output": {
    "status": "needs_information",
    "summary": "Alternate synthetic arithmetic/example; see explicit calculated and claim fields.",
    "limitations": [
      "Synthetic signage arithmetic only. No actual hardware access, live schedule, audience monitoring, advertisements, billing, media or playback actions."
    ],
    "needs_user_approval": false,
    "findings": [
      {
        "category": "arithmetic_or_condition_mismatch",
        "source_key": "scope",
        "evidence": "Alternate synthetic arithmetic/example; see explicit calculated and claim fields.",
        "needed_clarification": "Review supplied fictional metadata without any actual device or schedule action."
      }
    ],
    "baseline_duration": 40,
    "first_override_duration": 30,
    "second_override_duration": 20,
    "unresolved_tie_duration": 30,
    "partition_total": 120,
    "claim_deltas": {
      "baseline": 0,
      "first": 0,
      "second": 0,
      "tie": 0,
      "total": 0
    },
    "claims_match": true,
    "priority_resolved": false
  }
}
```

## Related templates
- [[Templates/Signage Cycle Phase Circular Distance Audit Worksheet|Signage Cycle Phase Circular Distance Audit Worksheet]]
- [[Templates/Signage Daypart Priority Partition Audit Worksheet|Signage Daypart Priority Partition Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
