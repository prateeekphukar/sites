# Synthetic Example

All values fabricated and bounded; no actual floral supply, arrangement or purchase claim.

## Floral Two Role Flex Pool Coverage Bound Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "count",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "role_a": {
    "id": "ROLE-A",
    "demand": 10,
    "dedicated": 7,
    "evidence": "AE1"
  },
  "role_b": {
    "id": "ROLE-B",
    "demand": 9,
    "dedicated": 3,
    "evidence": "BE1"
  },
  "flex_pool": {
    "id": "FLEX-A",
    "supply": 5,
    "evidence": "FE1"
  },
  "claimed_a": 3,
  "claimed_b": 6,
  "claimed_uncovered": 0,
  "claimed_unused": 0,
  "claimed_covered": 19
}
```

### Expected review
10/9 dedicated7/3 flex5 => a3,b6,U4,V0,C15; claims U0/C19 wrong. Flex9 meets aggregate.

```json
{
  "status": "needs_information",
  "summary": "10/9 dedicated7/3 flex5 => a3,b6,U4,V0,C15; claims U0/C19 wrong. Flex9 meets aggregate.",
  "limitations": [
    "Synthetic count arithmetic only. No real floral purchase/design/substitution/stock/pricing advice, choices or actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "condition_or_claim_mismatch",
      "source_key": "scope",
      "evidence": "10/9 dedicated7/3 flex5 => a3,b6,U4,V0,C15; claims U0/C19 wrong. Flex9 meets aggregate.",
      "needed_clarification": "Review supplied fictional counts; no actual flower, stock, purchase or design action."
    }
  ],
  "deficit_a": 3,
  "deficit_b": 6,
  "uncovered": 4,
  "unused_flex": 0,
  "covered": 15,
  "a_delta": 0,
  "b_delta": 0,
  "uncovered_delta": 4,
  "unused_delta": 0,
  "covered_delta": -4,
  "claims_match": false,
  "complete_coverage": false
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
    "role_a": {
      "id": "ROLE-A",
      "demand": 10,
      "dedicated": 7,
      "evidence": "AE1"
    },
    "role_b": {
      "id": "ROLE-B",
      "demand": 9,
      "dedicated": 3,
      "evidence": "BE1"
    },
    "flex_pool": {
      "id": "FLEX-A",
      "supply": 9,
      "evidence": "FE1"
    },
    "claimed_a": 3,
    "claimed_b": 6,
    "claimed_uncovered": 0,
    "claimed_unused": 0,
    "claimed_covered": 19
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate fictional arithmetic and independent claims.",
    "limitations": [
      "Synthetic count arithmetic only. No real floral purchase/design/substitution/stock/pricing advice, choices or actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "deficit_a": 3,
    "deficit_b": 6,
    "uncovered": 0,
    "unused_flex": 0,
    "covered": 19,
    "a_delta": 0,
    "b_delta": 0,
    "uncovered_delta": 0,
    "unused_delta": 0,
    "covered_delta": 0,
    "claims_match": true,
    "complete_coverage": true
  }
}
```

## Floral Balanced Stem Count Quotient Remainder Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "count",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "total": 47,
  "n": 8,
  "lo": 5,
  "hi": 6,
  "claimed_q": 5,
  "claimed_r": 7,
  "claimed_low": 1,
  "claimed_high": 7,
  "claimed_max": 6,
  "claimed_within": true
}
```

### Expected review
47/8 q5 r7; 1 low 7 high max6 within5..6. Change hi5 truthful false still held.

```json
{
  "status": "ready",
  "summary": "47/8 q5 r7; 1 low 7 high max6 within5..6. Change hi5 truthful false still held.",
  "limitations": [
    "Synthetic count arithmetic only. No real floral purchase/design/substitution/stock/pricing advice, choices or actions."
  ],
  "needs_user_approval": false,
  "findings": [],
  "q": 5,
  "r": 7,
  "low_count": 1,
  "high_count": 7,
  "maximum": 6,
  "within": true,
  "q_delta": 0,
  "r_delta": 0,
  "low_delta": 0,
  "high_delta": 0,
  "max_delta": 0,
  "flag_matches": true,
  "claims_match": true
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
    "total": 47,
    "n": 8,
    "lo": 5,
    "hi": 5,
    "claimed_q": 5,
    "claimed_r": 7,
    "claimed_low": 1,
    "claimed_high": 7,
    "claimed_max": 6,
    "claimed_within": false
  },
  "expected_output": {
    "status": "needs_information",
    "summary": "Alternate fictional arithmetic and independent claims.",
    "limitations": [
      "Synthetic count arithmetic only. No real floral purchase/design/substitution/stock/pricing advice, choices or actions."
    ],
    "needs_user_approval": false,
    "findings": [
      {
        "category": "condition_or_claim_mismatch",
        "source_key": "scope",
        "evidence": "Alternate fictional arithmetic and independent claims.",
        "needed_clarification": "Review supplied fictional counts; no actual flower, stock, purchase or design action."
      }
    ],
    "q": 5,
    "r": 7,
    "low_count": 1,
    "high_count": 7,
    "maximum": 6,
    "within": false,
    "q_delta": 0,
    "r_delta": 0,
    "low_delta": 0,
    "high_delta": 0,
    "max_delta": 0,
    "flag_matches": true,
    "claims_match": true
  }
}
```

## Related templates
- [[Templates/Floral Two Role Flex Pool Coverage Bound Audit Worksheet|Floral Two Role Flex Pool Coverage Bound Audit Worksheet]]
- [[Templates/Floral Balanced Stem Count Quotient Remainder Audit Worksheet|Floral Balanced Stem Count Quotient Remainder Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
