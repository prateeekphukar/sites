# Synthetic Example

All mass and ratio records invented solely for arithmetic audit, not recipes or instructions.

## Bread Feed Ratio Integer Reserve Closure Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "g",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "total_mass": 250,
  "ratio_a": 1,
  "ratio_b": 2,
  "ratio_c": 2,
  "use_mass": 180,
  "reserve_mass": 50,
  "claimed_a": 50,
  "claimed_b": 100,
  "claimed_c": 100,
  "claimed_leftover": 0
}
```

### Expected review
250 with1:2:2 gives50/100/100. use180 reserve50 =>left20; claim0 wrong, corrected20 passes.

```json
{
  "status": "needs_information",
  "summary": "250 with1:2:2 gives50/100/100. use180 reserve50 =>left20; claim0 wrong, corrected20 passes.",
  "limitations": [
    "Fictional component-record arithmetic only. No recipe, feeding, starter health, food preparation/safety, storage or purchase recommendations/actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "independent_claim_mismatch",
      "source_key": "scope",
      "evidence": "250 with1:2:2 gives50/100/100. use180 reserve50 =>left20; claim0 wrong, corrected20 passes.",
      "needed_clarification": "Review supplied fictional claims; no actual recipe or preparation action."
    }
  ],
  "component_a": 50,
  "component_b": 100,
  "component_c": 100,
  "component_total": 250,
  "leftover": 20,
  "a_delta": 0,
  "b_delta": 0,
  "c_delta": 0,
  "leftover_delta": 20,
  "claims_match": false
}
```

### Corrected independent claims
```json
{
  "name": "corrected_claims",
  "input": {
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "unit": "g",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "total_mass": 250,
    "ratio_a": 1,
    "ratio_b": 2,
    "ratio_c": 2,
    "use_mass": 180,
    "reserve_mass": 50,
    "claimed_a": 50,
    "claimed_b": 100,
    "claimed_c": 100,
    "claimed_leftover": 20
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic independent claims match the exact calculated records.",
    "limitations": [
      "Fictional component-record arithmetic only. No recipe, feeding, starter health, food preparation/safety, storage or purchase recommendations/actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "component_a": 50,
    "component_b": 100,
    "component_c": 100,
    "component_total": 250,
    "leftover": 20,
    "a_delta": 0,
    "b_delta": 0,
    "c_delta": 0,
    "leftover_delta": 0,
    "claims_match": true
  }
}
```

## Related templates
- [[Templates/Bread Feed Ratio Integer Reserve Closure Audit Worksheet|Bread Feed Ratio Integer Reserve Closure Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
