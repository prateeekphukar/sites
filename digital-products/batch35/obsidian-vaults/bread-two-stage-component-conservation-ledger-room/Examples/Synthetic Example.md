# Synthetic Example

All mass and ratio records invented solely for arithmetic audit, not recipes or instructions.

## Bread Two Stage Component Conservation Ledger

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "g",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "initial_flour": 100,
  "initial_water": 70,
  "stages": [
    {
      "alias": "STAGE-A",
      "sequence": 1,
      "remove_flour": 30,
      "remove_water": 20,
      "add_flour": 60,
      "add_water": 40,
      "claimed_flour": 140,
      "claimed_water": 80,
      "evidence": "SE1"
    },
    {
      "alias": "STAGE-B",
      "sequence": 2,
      "remove_flour": 40,
      "remove_water": 30,
      "add_flour": 20,
      "add_water": 50,
      "claimed_flour": 110,
      "claimed_water": 110,
      "evidence": "SE2"
    }
  ]
}
```

### Expected review
Stage1 130/90; Stage2 110/110. Claim incorrect stage1 but final exact held; corrected first stage matches.

```json
{
  "status": "needs_information",
  "summary": "Stage1 130/90; Stage2 110/110. Claim incorrect stage1 but final exact held; corrected first stage matches.",
  "limitations": [
    "Fictional component-record arithmetic only. No recipe, feeding, starter health, food preparation/safety, storage or purchase recommendations/actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "independent_claim_mismatch",
      "source_key": "scope",
      "evidence": "Stage1 130/90; Stage2 110/110. Claim incorrect stage1 but final exact held; corrected first stage matches.",
      "needed_clarification": "Review supplied fictional claims; no actual recipe or preparation action."
    }
  ],
  "stage_results": [
    {
      "alias": "STAGE-A",
      "calculated_flour": 130,
      "calculated_water": 90,
      "flour_delta": -10,
      "water_delta": 10
    },
    {
      "alias": "STAGE-B",
      "calculated_flour": 110,
      "calculated_water": 110,
      "flour_delta": 0,
      "water_delta": 0
    }
  ],
  "final_flour": 110,
  "final_water": 110,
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
    "initial_flour": 100,
    "initial_water": 70,
    "stages": [
      {
        "alias": "STAGE-A",
        "sequence": 1,
        "remove_flour": 30,
        "remove_water": 20,
        "add_flour": 60,
        "add_water": 40,
        "claimed_flour": 130,
        "claimed_water": 90,
        "evidence": "SE1"
      },
      {
        "alias": "STAGE-B",
        "sequence": 2,
        "remove_flour": 40,
        "remove_water": 30,
        "add_flour": 20,
        "add_water": 50,
        "claimed_flour": 110,
        "claimed_water": 110,
        "evidence": "SE2"
      }
    ]
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic independent claims match the exact calculated records.",
    "limitations": [
      "Fictional component-record arithmetic only. No recipe, feeding, starter health, food preparation/safety, storage or purchase recommendations/actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "stage_results": [
      {
        "alias": "STAGE-A",
        "calculated_flour": 130,
        "calculated_water": 90,
        "flour_delta": 0,
        "water_delta": 0
      },
      {
        "alias": "STAGE-B",
        "calculated_flour": 110,
        "calculated_water": 110,
        "flour_delta": 0,
        "water_delta": 0
      }
    ],
    "final_flour": 110,
    "final_water": 110,
    "claims_match": true
  }
}
```

## Bread Flour Class Including Starter Residual Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "g",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "total_flour_target": 500,
  "class_a_bps": 3000,
  "starter_class_a": 100,
  "starter_class_b": 50,
  "claimed_target_a": 150,
  "claimed_target_b": 350,
  "claimed_fresh_a": 100,
  "claimed_fresh_b": 250,
  "claimed_fresh_total": 350
}
```

### Expected review
Target150/350; starter100/50; fresh50/300=350. Wrong100/250 same total held; corrected passes.

```json
{
  "status": "needs_information",
  "summary": "Target150/350; starter100/50; fresh50/300=350. Wrong100/250 same total held; corrected passes.",
  "limitations": [
    "Fictional component-record arithmetic only. No recipe, feeding, starter health, food preparation/safety, storage or purchase recommendations/actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "independent_claim_mismatch",
      "source_key": "scope",
      "evidence": "Target150/350; starter100/50; fresh50/300=350. Wrong100/250 same total held; corrected passes.",
      "needed_clarification": "Review supplied fictional claims; no actual recipe or preparation action."
    }
  ],
  "target_a": 150,
  "target_b": 350,
  "fresh_a": 50,
  "fresh_b": 300,
  "fresh_total": 350,
  "target_a_delta": 0,
  "target_b_delta": 0,
  "fresh_a_delta": -50,
  "fresh_b_delta": 50,
  "fresh_total_delta": 0,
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
    "total_flour_target": 500,
    "class_a_bps": 3000,
    "starter_class_a": 100,
    "starter_class_b": 50,
    "claimed_target_a": 150,
    "claimed_target_b": 350,
    "claimed_fresh_a": 50,
    "claimed_fresh_b": 300,
    "claimed_fresh_total": 350
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic independent claims match the exact calculated records.",
    "limitations": [
      "Fictional component-record arithmetic only. No recipe, feeding, starter health, food preparation/safety, storage or purchase recommendations/actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "target_a": 150,
    "target_b": 350,
    "fresh_a": 50,
    "fresh_b": 300,
    "fresh_total": 350,
    "target_a_delta": 0,
    "target_b_delta": 0,
    "fresh_a_delta": 0,
    "fresh_b_delta": 0,
    "fresh_total_delta": 0,
    "claims_match": true
  }
}
```

## Related templates
- [[Templates/Bread Two Stage Component Conservation Ledger Worksheet|Bread Two Stage Component Conservation Ledger Worksheet]]
- [[Templates/Bread Flour Class Including Starter Residual Audit Worksheet|Bread Flour Class Including Starter Residual Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
