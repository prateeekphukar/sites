# Synthetic Example

All supplied values fictitious; not real playback, schedules or monitoring.

## Signage Counter Generation Reset Delta Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "count",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "counter_alias": "COUNTER-A",
  "prior": {
    "id": "READ-A",
    "generation": "GEN-A",
    "sequence": 1,
    "value": 100,
    "evidence": "RE1"
  },
  "current": {
    "id": "READ-B",
    "generation": "GEN-B",
    "sequence": 3,
    "value": 20,
    "evidence": "RE2"
  },
  "reset": {
    "id": "RESET-A",
    "counter_alias": "COUNTER-A",
    "prior_id": "READ-A",
    "current_id": "READ-B",
    "from_generation": "GEN-A",
    "to_generation": "GEN-B",
    "sequence": 2,
    "old_terminal": 130,
    "new_opening": 0,
    "evidence": "XE1"
  },
  "claimed_pre": 30,
  "claimed_post": 20,
  "claimed_total": 50
}
```

### Expected review
Different gen linked terminal130 prior100 =>30; current20 opening0 =>20; total50. Same gen100→120 reset null yields20/0/20.

```json
{
  "status": "ready",
  "summary": "Different gen linked terminal130 prior100 =>30; current20 opening0 =>20; total50. Same gen100→120 reset null yields20/0/20.",
  "limitations": [
    "Synthetic signage arithmetic only. No actual hardware access, live schedule, audience monitoring, advertisements, billing, media or playback actions."
  ],
  "needs_user_approval": false,
  "findings": [],
  "same_generation": false,
  "pre_delta": 30,
  "post_delta": 20,
  "total_delta": 50,
  "pre_claim_delta": 0,
  "post_claim_delta": 0,
  "total_claim_delta": 0,
  "claims_match": true
}
```

### Alternate boundary or corrected input
```json
{
  "name": "alternate_boundary_or_corrected",
  "input": {
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "unit": "count",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "counter_alias": "COUNTER-A",
    "prior": {
      "id": "READ-A",
      "generation": "GEN-A",
      "sequence": 1,
      "value": 100,
      "evidence": "RE1"
    },
    "current": {
      "id": "READ-B",
      "generation": "GEN-A",
      "sequence": 3,
      "value": 120,
      "evidence": "RE2"
    },
    "reset": null,
    "claimed_pre": 20,
    "claimed_post": 0,
    "claimed_total": 20
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic arithmetic/example; see explicit calculated and claim fields.",
    "limitations": [
      "Synthetic signage arithmetic only. No actual hardware access, live schedule, audience monitoring, advertisements, billing, media or playback actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "same_generation": true,
    "pre_delta": 20,
    "post_delta": 0,
    "total_delta": 20,
    "pre_claim_delta": 0,
    "post_claim_delta": 0,
    "total_claim_delta": 0,
    "claims_match": true
  }
}
```

## Related templates
- [[Templates/Signage Counter Generation Reset Delta Audit Worksheet|Signage Counter Generation Reset Delta Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
