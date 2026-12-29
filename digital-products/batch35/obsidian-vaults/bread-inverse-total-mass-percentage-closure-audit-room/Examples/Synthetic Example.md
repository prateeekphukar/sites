# Synthetic Example

All mass and ratio records invented solely for arithmetic audit, not recipes or instructions.

## Bread Inverse Total Mass Percentage Closure Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "g",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "total_mass": 1800,
  "hydration_bps": 7000,
  "salt_bps": 200,
  "extra_bps": 800,
  "claimed_flour": 1000,
  "claimed_water": 700,
  "claimed_salt": 30,
  "claimed_extra": 70
}
```

### Expected review
M1800 denominator18000, F1000, W700 salt20 extra80. Claims30/70 sum same but component−10/+10 held.

```json
{
  "status": "needs_information",
  "summary": "M1800 denominator18000, F1000, W700 salt20 extra80. Claims30/70 sum same but component−10/+10 held.",
  "limitations": [
    "Fictional component-record arithmetic only. No recipe, feeding, starter health, food preparation/safety, storage or purchase recommendations/actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "independent_claim_mismatch",
      "source_key": "scope",
      "evidence": "M1800 denominator18000, F1000, W700 salt20 extra80. Claims30/70 sum same but component−10/+10 held.",
      "needed_clarification": "Review supplied fictional claims; no actual recipe or preparation action."
    }
  ],
  "flour": 1000,
  "water": 700,
  "salt": 20,
  "extra": 80,
  "closure_total": 1800,
  "claimed_total": 1800,
  "component_deltas": {
    "flour": 0,
    "water": 0,
    "salt": -10,
    "extra": 10
  },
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
    "total_mass": 1800,
    "hydration_bps": 7000,
    "salt_bps": 200,
    "extra_bps": 800,
    "claimed_flour": 1000,
    "claimed_water": 700,
    "claimed_salt": 20,
    "claimed_extra": 80
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic independent claims match the exact calculated records.",
    "limitations": [
      "Fictional component-record arithmetic only. No recipe, feeding, starter health, food preparation/safety, storage or purchase recommendations/actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "flour": 1000,
    "water": 700,
    "salt": 20,
    "extra": 80,
    "closure_total": 1800,
    "claimed_total": 1800,
    "component_deltas": {
      "flour": 0,
      "water": 0,
      "salt": 0,
      "extra": 0
    },
    "claims_match": true
  }
}
```

## Bread Starter Hydration Substitution Equivalence Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "g",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "original_starter_mass": 170,
  "old_hydration_bps": 7000,
  "new_hydration_bps": 10000,
  "old_fresh_water": 300,
  "claimed_new_starter_mass": 200,
  "claimed_new_fresh_water": 300
}
```

### Expected review
S170 at7000bp gives F100/W70; new water100 mass200, fresh-water270. Claimed300 wrong by−30, corrected270 passes.

```json
{
  "status": "needs_information",
  "summary": "S170 at7000bp gives F100/W70; new water100 mass200, fresh-water270. Claimed300 wrong by−30, corrected270 passes.",
  "limitations": [
    "Fictional component-record arithmetic only. No recipe, feeding, starter health, food preparation/safety, storage or purchase recommendations/actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "independent_claim_mismatch",
      "source_key": "scope",
      "evidence": "S170 at7000bp gives F100/W70; new water100 mass200, fresh-water270. Claimed300 wrong by−30, corrected270 passes.",
      "needed_clarification": "Review supplied fictional claims; no actual recipe or preparation action."
    }
  ],
  "original_flour": 100,
  "original_water": 70,
  "new_water": 100,
  "new_starter_mass": 200,
  "new_fresh_water": 270,
  "starter_claim_delta": 0,
  "water_claim_delta": -30,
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
    "original_starter_mass": 170,
    "old_hydration_bps": 7000,
    "new_hydration_bps": 10000,
    "old_fresh_water": 300,
    "claimed_new_starter_mass": 200,
    "claimed_new_fresh_water": 270
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic independent claims match the exact calculated records.",
    "limitations": [
      "Fictional component-record arithmetic only. No recipe, feeding, starter health, food preparation/safety, storage or purchase recommendations/actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "original_flour": 100,
    "original_water": 70,
    "new_water": 100,
    "new_starter_mass": 200,
    "new_fresh_water": 270,
    "starter_claim_delta": 0,
    "water_claim_delta": 0,
    "claims_match": true
  }
}
```

## Bread Total Flour Basis Hydration Salt Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "g",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "fresh_flour": 400,
  "fresh_water": 280,
  "starter_flour": 50,
  "starter_water": 50,
  "salt": 9,
  "claimed_total_flour": 450,
  "claimed_total_water": 330,
  "claimed_total_mass": 789,
  "claimed_hydration_bps": 7000,
  "claimed_salt_bps": 225
}
```

### Expected review
TF450 TW330 full mass789; hydration floor7333bp salt200bp; added-only7000/225 cannot substitute.

```json
{
  "status": "needs_information",
  "summary": "TF450 TW330 full mass789; hydration floor7333bp salt200bp; added-only7000/225 cannot substitute.",
  "limitations": [
    "Fictional component-record arithmetic only. No recipe, feeding, starter health, food preparation/safety, storage or purchase recommendations/actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "independent_claim_mismatch",
      "source_key": "scope",
      "evidence": "TF450 TW330 full mass789; hydration floor7333bp salt200bp; added-only7000/225 cannot substitute.",
      "needed_clarification": "Review supplied fictional claims; no actual recipe or preparation action."
    }
  ],
  "total_flour": 450,
  "total_water": 330,
  "total_mass": 789,
  "hydration_bps": 7333,
  "salt_bps": 200,
  "added_only_hydration_bps": 7000,
  "added_only_salt_bps": 225,
  "claim_deltas": {
    "flour": 0,
    "water": 0,
    "mass": 0,
    "hydration": 333,
    "salt": -25
  },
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
    "fresh_flour": 400,
    "fresh_water": 280,
    "starter_flour": 50,
    "starter_water": 50,
    "salt": 9,
    "claimed_total_flour": 450,
    "claimed_total_water": 330,
    "claimed_total_mass": 789,
    "claimed_hydration_bps": 7333,
    "claimed_salt_bps": 200
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic independent claims match the exact calculated records.",
    "limitations": [
      "Fictional component-record arithmetic only. No recipe, feeding, starter health, food preparation/safety, storage or purchase recommendations/actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "total_flour": 450,
    "total_water": 330,
    "total_mass": 789,
    "hydration_bps": 7333,
    "salt_bps": 200,
    "added_only_hydration_bps": 7000,
    "added_only_salt_bps": 225,
    "claim_deltas": {
      "flour": 0,
      "water": 0,
      "mass": 0,
      "hydration": 0,
      "salt": 0
    },
    "claims_match": true
  }
}
```

## Related templates
- [[Templates/Bread Inverse Total Mass Percentage Closure Audit Worksheet|Bread Inverse Total Mass Percentage Closure Audit Worksheet]]
- [[Templates/Bread Starter Hydration Substitution Equivalence Audit Worksheet|Bread Starter Hydration Substitution Equivalence Audit Worksheet]]
- [[Templates/Bread Total Flour Basis Hydration Salt Audit Worksheet|Bread Total Flour Basis Hydration Salt Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
