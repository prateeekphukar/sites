# Synthetic Example

All supplied values fictitious; not real playback, schedules or monitoring.

## Signage Nested Playlist Multiplicity Duration Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "s",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "root_item": {
    "alias": "A",
    "duration": 10,
    "count": 2,
    "evidence": "RE1"
  },
  "child_alias": "CHILD-X",
  "child_items": [
    {
      "alias": "B",
      "duration": 5,
      "count": 3,
      "evidence": "CE1"
    },
    {
      "alias": "C",
      "duration": 7,
      "count": 1,
      "evidence": "CE2"
    }
  ],
  "child_repeat": 2,
  "child_evidence": "CE3",
  "claimed_child_count": 4,
  "claimed_child_duration": 22,
  "claimed_root_count": 6,
  "claimed_root_duration": 42
}
```

### Expected review
Child4 occurrences/22s, repeat2=>8/44, root10/64. Claimed child-once root6/42 wrong despite correct child.

```json
{
  "status": "needs_information",
  "summary": "Child4 occurrences/22s, repeat2=>8/44, root10/64. Claimed child-once root6/42 wrong despite correct child.",
  "limitations": [
    "Synthetic signage arithmetic only. No actual hardware access, live schedule, audience monitoring, advertisements, billing, media or playback actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_or_condition_mismatch",
      "source_key": "scope",
      "evidence": "Child4 occurrences/22s, repeat2=>8/44, root10/64. Claimed child-once root6/42 wrong despite correct child.",
      "needed_clarification": "Review supplied fictional metadata without any actual device or schedule action."
    }
  ],
  "child_count": 4,
  "child_duration": 22,
  "expanded_child_count": 8,
  "expanded_child_duration": 44,
  "root_count": 10,
  "root_duration": 64,
  "claim_deltas": {
    "child_count": 0,
    "child_duration": 0,
    "root_count": 4,
    "root_duration": 22
  },
  "claims_match": false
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
    "root_item": {
      "alias": "A",
      "duration": 10,
      "count": 2,
      "evidence": "RE1"
    },
    "child_alias": "CHILD-X",
    "child_items": [
      {
        "alias": "B",
        "duration": 5,
        "count": 3,
        "evidence": "CE1"
      },
      {
        "alias": "C",
        "duration": 7,
        "count": 1,
        "evidence": "CE2"
      }
    ],
    "child_repeat": 2,
    "child_evidence": "CE3",
    "claimed_child_count": 4,
    "claimed_child_duration": 22,
    "claimed_root_count": 10,
    "claimed_root_duration": 64
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic arithmetic/example; see explicit calculated and claim fields.",
    "limitations": [
      "Synthetic signage arithmetic only. No actual hardware access, live schedule, audience monitoring, advertisements, billing, media or playback actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "child_count": 4,
    "child_duration": 22,
    "expanded_child_count": 8,
    "expanded_child_duration": 44,
    "root_count": 10,
    "root_duration": 64,
    "claim_deltas": {
      "child_count": 0,
      "child_duration": 0,
      "root_count": 0,
      "root_duration": 0
    },
    "claims_match": true
  }
}
```

## Signage Periodic Slot Complete Play Window Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "s",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "epoch": 0,
  "period": 60,
  "offset": 10,
  "duration": 8,
  "window_start": 17,
  "window_end": 137,
  "claimed_count": 2,
  "claimed_first": 70,
  "claimed_last": 130
}
```

### Expected review
e0 o10 L60 d8 window[17,137) contains one complete start70, not130. End138 contains2, last130.

```json
{
  "status": "needs_information",
  "summary": "e0 o10 L60 d8 window[17,137) contains one complete start70, not130. End138 contains2, last130.",
  "limitations": [
    "Synthetic signage arithmetic only. No actual hardware access, live schedule, audience monitoring, advertisements, billing, media or playback actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_or_condition_mismatch",
      "source_key": "scope",
      "evidence": "e0 o10 L60 d8 window[17,137) contains one complete start70, not130. End138 contains2, last130.",
      "needed_clarification": "Review supplied fictional metadata without any actual device or schedule action."
    }
  ],
  "complete_count": 1,
  "first_start": 70,
  "last_start": 70,
  "count_delta": -1,
  "first_matches": true,
  "last_matches": false,
  "claims_match": false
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
    "epoch": 0,
    "period": 60,
    "offset": 10,
    "duration": 8,
    "window_start": 17,
    "window_end": 138,
    "claimed_count": 2,
    "claimed_first": 70,
    "claimed_last": 130
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic arithmetic/example; see explicit calculated and claim fields.",
    "limitations": [
      "Synthetic signage arithmetic only. No actual hardware access, live schedule, audience monitoring, advertisements, billing, media or playback actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "complete_count": 2,
    "first_start": 70,
    "last_start": 130,
    "count_delta": 0,
    "first_matches": true,
    "last_matches": true,
    "claims_match": true
  }
}
```

## Signage Unequal Slot Airtime Denominator Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "s",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "target": "T",
  "slots": [
    {
      "alias": "T",
      "duration": 10,
      "count": 2,
      "evidence": "SE1"
    },
    {
      "alias": "H",
      "duration": 15,
      "count": 1,
      "evidence": "SE2"
    },
    {
      "alias": "F",
      "duration": 5,
      "count": 2,
      "evidence": "SE3"
    }
  ],
  "claimed_target_duration": 20,
  "claimed_full_duration": 45,
  "claimed_share_bps": 4000
}
```

### Expected review
Target20 full45 =>4444bps, count2/5=4000 diagnostic; claimed4000 wrong, corrected4444 passes.

```json
{
  "status": "needs_information",
  "summary": "Target20 full45 =>4444bps, count2/5=4000 diagnostic; claimed4000 wrong, corrected4444 passes.",
  "limitations": [
    "Synthetic signage arithmetic only. No actual hardware access, live schedule, audience monitoring, advertisements, billing, media or playback actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_or_condition_mismatch",
      "source_key": "scope",
      "evidence": "Target20 full45 =>4444bps, count2/5=4000 diagnostic; claimed4000 wrong, corrected4444 passes.",
      "needed_clarification": "Review supplied fictional metadata without any actual device or schedule action."
    }
  ],
  "target_duration": 20,
  "full_duration": 45,
  "target_count": 2,
  "full_count": 5,
  "airtime_share_bps": 4444,
  "count_share_bps_diagnostic": 4000,
  "target_delta": 0,
  "full_delta": 0,
  "share_delta": 444,
  "claims_match": false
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
    "target": "T",
    "slots": [
      {
        "alias": "T",
        "duration": 10,
        "count": 2,
        "evidence": "SE1"
      },
      {
        "alias": "H",
        "duration": 15,
        "count": 1,
        "evidence": "SE2"
      },
      {
        "alias": "F",
        "duration": 5,
        "count": 2,
        "evidence": "SE3"
      }
    ],
    "claimed_target_duration": 20,
    "claimed_full_duration": 45,
    "claimed_share_bps": 4444
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic arithmetic/example; see explicit calculated and claim fields.",
    "limitations": [
      "Synthetic signage arithmetic only. No actual hardware access, live schedule, audience monitoring, advertisements, billing, media or playback actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "target_duration": 20,
    "full_duration": 45,
    "target_count": 2,
    "full_count": 5,
    "airtime_share_bps": 4444,
    "count_share_bps_diagnostic": 4000,
    "target_delta": 0,
    "full_delta": 0,
    "share_delta": 0,
    "claims_match": true
  }
}
```

## Related templates
- [[Templates/Signage Nested Playlist Multiplicity Duration Audit Worksheet|Signage Nested Playlist Multiplicity Duration Audit Worksheet]]
- [[Templates/Signage Periodic Slot Complete Play Window Audit Worksheet|Signage Periodic Slot Complete Play Window Audit Worksheet]]
- [[Templates/Signage Unequal Slot Airtime Denominator Audit Worksheet|Signage Unequal Slot Airtime Denominator Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
