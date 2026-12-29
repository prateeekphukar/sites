# Synthetic Example

All values fabricated and bounded; no actual floral supply, arrangement or purchase claim.

## Floral Two Variety Zero Remainder Cycle Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "count",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "varieties": [
    {
      "alias": "V-A",
      "a": 6,
      "b": 10,
      "evidence": "VE1"
    },
    {
      "alias": "V-B",
      "a": 4,
      "b": 12,
      "evidence": "VE2"
    }
  ],
  "claimed_c1": 5,
  "claimed_c2": 3,
  "claimed_cycle": 15,
  "claimed_bunch_1": 8,
  "claimed_bunch_2": 5
}
```

### Expected review
6/10 requires c1=5;4/12 c2=3; L15, bunch9/5. Claim8 for first held.

```json
{
  "status": "needs_information",
  "summary": "6/10 requires c1=5;4/12 c2=3; L15, bunch9/5. Claim8 for first held.",
  "limitations": [
    "Synthetic count arithmetic only. No real floral purchase/design/substitution/stock/pricing advice, choices or actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "condition_or_claim_mismatch",
      "source_key": "scope",
      "evidence": "6/10 requires c1=5;4/12 c2=3; L15, bunch9/5. Claim8 for first held.",
      "needed_clarification": "Review supplied fictional counts; no actual flower, stock, purchase or design action."
    }
  ],
  "c1": 5,
  "c2": 3,
  "cycle": 15,
  "bunch_1": 9,
  "bunch_2": 5,
  "c1_delta": 0,
  "c2_delta": 0,
  "cycle_delta": 0,
  "bunch_1_delta": 1,
  "bunch_2_delta": 0,
  "claims_match": false
}
```

### Alternate examples
```json
{
  "name": "corrected_or_alternate",
  "input": {
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "unit": "count",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "varieties": [
      {
        "alias": "V-A",
        "a": 6,
        "b": 10,
        "evidence": "VE1"
      },
      {
        "alias": "V-B",
        "a": 4,
        "b": 12,
        "evidence": "VE2"
      }
    ],
    "claimed_c1": 5,
    "claimed_c2": 3,
    "claimed_cycle": 15,
    "claimed_bunch_1": 9,
    "claimed_bunch_2": 5
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate fictional arithmetic and independent claims.",
    "limitations": [
      "Synthetic count arithmetic only. No real floral purchase/design/substitution/stock/pricing advice, choices or actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "c1": 5,
    "c2": 3,
    "cycle": 15,
    "bunch_1": 9,
    "bunch_2": 5,
    "c1_delta": 0,
    "c2_delta": 0,
    "cycle_delta": 0,
    "bunch_1_delta": 0,
    "bunch_2_delta": 0,
    "claims_match": true
  }
}
```

## Floral Integer Substitution Ratio Residual Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "count",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "original": {
    "id": "ORIG-A",
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "unit": "count",
    "evidence": "OE1"
  },
  "substitute": {
    "id": "SUB-A",
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "unit": "count",
    "evidence": "SE1"
  },
  "need": 17,
  "primary": 8,
  "available_sub": 10,
  "original_per_group": 2,
  "sub_per_group": 3,
  "claimed_groups": 3,
  "claimed_equivalent": 6,
  "claimed_used": 9,
  "claimed_unmet": 0,
  "claimed_unused": 1
}
```

### Expected review
17,8,10,2,3 => groups3 equiv6 used9 unmet3 unused1. Claim unmet0 wrong despite valid groups.

```json
{
  "status": "needs_information",
  "summary": "17,8,10,2,3 => groups3 equiv6 used9 unmet3 unused1. Claim unmet0 wrong despite valid groups.",
  "limitations": [
    "Synthetic count arithmetic only. No real floral purchase/design/substitution/stock/pricing advice, choices or actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "condition_or_claim_mismatch",
      "source_key": "scope",
      "evidence": "17,8,10,2,3 => groups3 equiv6 used9 unmet3 unused1. Claim unmet0 wrong despite valid groups.",
      "needed_clarification": "Review supplied fictional counts; no actual flower, stock, purchase or design action."
    }
  ],
  "groups": 3,
  "equivalent": 6,
  "used": 9,
  "unmet": 3,
  "unused": 1,
  "group_delta": 0,
  "equivalent_delta": 0,
  "used_delta": 0,
  "unmet_delta": 3,
  "unused_delta": 0,
  "claims_match": false
}
```

### Alternate examples
```json
{
  "name": "corrected_or_alternate",
  "input": {
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "unit": "count",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "original": {
      "id": "ORIG-A",
      "scope_alias": "DEMO-A",
      "revision": "V1",
      "unit": "count",
      "evidence": "OE1"
    },
    "substitute": {
      "id": "SUB-A",
      "scope_alias": "DEMO-A",
      "revision": "V1",
      "unit": "count",
      "evidence": "SE1"
    },
    "need": 17,
    "primary": 8,
    "available_sub": 10,
    "original_per_group": 2,
    "sub_per_group": 3,
    "claimed_groups": 3,
    "claimed_equivalent": 6,
    "claimed_used": 9,
    "claimed_unmet": 3,
    "claimed_unused": 1
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate fictional arithmetic and independent claims.",
    "limitations": [
      "Synthetic count arithmetic only. No real floral purchase/design/substitution/stock/pricing advice, choices or actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "groups": 3,
    "equivalent": 6,
    "used": 9,
    "unmet": 3,
    "unused": 1,
    "group_delta": 0,
    "equivalent_delta": 0,
    "used_delta": 0,
    "unmet_delta": 0,
    "unused_delta": 0,
    "claims_match": true
  }
}
```

## Related templates
- [[Templates/Floral Two Variety Zero Remainder Cycle Audit Worksheet|Floral Two Variety Zero Remainder Cycle Audit Worksheet]]
- [[Templates/Floral Integer Substitution Ratio Residual Audit Worksheet|Floral Integer Substitution Ratio Residual Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
