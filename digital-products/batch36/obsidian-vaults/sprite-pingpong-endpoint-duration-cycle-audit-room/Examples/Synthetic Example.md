# Synthetic Example

All values/aliases invented; no actual sprites, media or engine behavior claims.

## Sprite Ping Pong Endpoint Duration Cycle Audit

### Adverse valid-shaped input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "ms",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "frames": [
    {
      "alias": "A",
      "duration": 80,
      "evidence": "FE1"
    },
    {
      "alias": "B",
      "duration": 120,
      "evidence": "FE2"
    },
    {
      "alias": "C",
      "duration": 150,
      "evidence": "FE3"
    }
  ],
  "claimed_order": [
    "A",
    "B",
    "C",
    "C",
    "B",
    "A"
  ],
  "claimed_count": 6,
  "claimed_duration": 700
}
```

### Expected review
Expected ABCB count4 duration80+120+150+120=470. Claimed ABCCBA/6/700 mismatch; corrected passes.

```json
{
  "status": "needs_information",
  "summary": "Expected ABCB count4 duration80+120+150+120=470. Claimed ABCCBA/6/700 mismatch; corrected passes.",
  "limitations": [
    "Synthetic abstract geometry/timing only. No actual copyrighted images/media/sprites, file operations, engine activation/behavior/compatibility or actual game actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "geometry_or_claim_mismatch",
      "source_key": "scope",
      "evidence": "Expected ABCB count4 duration80+120+150+120=470. Claimed ABCCBA/6/700 mismatch; corrected passes.",
      "needed_clarification": "Resolve supplied abstract records; no actual asset or engine action."
    }
  ],
  "expected_order": [
    "A",
    "B",
    "C",
    "B"
  ],
  "expected_count": 4,
  "expected_duration": 470,
  "order_matches": false,
  "count_delta": -2,
  "duration_delta": -230,
  "claims_match": false
}
```

### Corrected or alternate case
```json
{
  "name": "corrected_or_alternate",
  "input": {
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "unit": "ms",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "frames": [
      {
        "alias": "A",
        "duration": 80,
        "evidence": "FE1"
      },
      {
        "alias": "B",
        "duration": 120,
        "evidence": "FE2"
      },
      {
        "alias": "C",
        "duration": 150,
        "evidence": "FE3"
      }
    ],
    "claimed_order": [
      "A",
      "B",
      "C",
      "B"
    ],
    "claimed_count": 4,
    "claimed_duration": 470
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic arithmetic and claims match.",
    "limitations": [
      "Synthetic abstract geometry/timing only. No actual copyrighted images/media/sprites, file operations, engine activation/behavior/compatibility or actual game actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "expected_order": [
      "A",
      "B",
      "C",
      "B"
    ],
    "expected_count": 4,
    "expected_duration": 470,
    "order_matches": true,
    "count_delta": 0,
    "duration_delta": 0,
    "claims_match": true
  }
}
```

## Related templates
- [[Templates/Sprite Ping Pong Endpoint Duration Cycle Audit Worksheet|Sprite Ping Pong Endpoint Duration Cycle Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
