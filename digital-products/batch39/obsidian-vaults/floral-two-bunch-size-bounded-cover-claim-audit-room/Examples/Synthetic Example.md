# Synthetic Example

All values fabricated and bounded; no actual floral supply, arrangement or purchase claim.

## Floral Two Bunch Size Bounded Cover Claim Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "count",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "packs": [
    {
      "id": "PACK-A",
      "size": 8,
      "cap": 3,
      "evidence": "PE1"
    },
    {
      "id": "PACK-B",
      "size": 11,
      "cap": 3,
      "evidence": "PE2"
    }
  ],
  "demand": 29,
  "claimed_i": 2,
  "claimed_j": 2,
  "claimed_total": 38,
  "claimed_excess": 9,
  "claimed_feasible": true
}
```

### Expected review
8/11 cap3/3 demand29 -> i1,j2,total30,excess1; claim2,2,38,9 wrong. No feasible solution yields nulls and held.

```json
{
  "status": "needs_information",
  "summary": "8/11 cap3/3 demand29 -> i1,j2,total30,excess1; claim2,2,38,9 wrong. No feasible solution yields nulls and held.",
  "limitations": [
    "Synthetic count arithmetic only. No real floral purchase/design/substitution/stock/pricing advice, choices or actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "condition_or_claim_mismatch",
      "source_key": "scope",
      "evidence": "8/11 cap3/3 demand29 -> i1,j2,total30,excess1; claim2,2,38,9 wrong. No feasible solution yields nulls and held.",
      "needed_clarification": "Review supplied fictional counts; no actual flower, stock, purchase or design action."
    }
  ],
  "i": 1,
  "j": 2,
  "total": 30,
  "excess": 1,
  "feasible": true,
  "i_delta": -1,
  "j_delta": 0,
  "total_delta": -8,
  "excess_delta": -8,
  "feasible_matches": true,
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
    "packs": [
      {
        "id": "PACK-A",
        "size": 8,
        "cap": 3,
        "evidence": "PE1"
      },
      {
        "id": "PACK-B",
        "size": 11,
        "cap": 3,
        "evidence": "PE2"
      }
    ],
    "demand": 29,
    "claimed_i": 1,
    "claimed_j": 2,
    "claimed_total": 30,
    "claimed_excess": 1,
    "claimed_feasible": true
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate fictional arithmetic and independent claims.",
    "limitations": [
      "Synthetic count arithmetic only. No real floral purchase/design/substitution/stock/pricing advice, choices or actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "i": 1,
    "j": 2,
    "total": 30,
    "excess": 1,
    "feasible": true,
    "i_delta": 0,
    "j_delta": 0,
    "total_delta": 0,
    "excess_delta": 0,
    "feasible_matches": true,
    "claims_match": true
  }
}
```

```json
{
  "name": "infeasible_explicit_null_claims",
  "input": {
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "unit": "count",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "packs": [
      {
        "id": "PACK-A",
        "size": 8,
        "cap": 3,
        "evidence": "PE1"
      },
      {
        "id": "PACK-B",
        "size": 11,
        "cap": 3,
        "evidence": "PE2"
      }
    ],
    "demand": 58,
    "claimed_i": null,
    "claimed_j": null,
    "claimed_total": null,
    "claimed_excess": null,
    "claimed_feasible": false
  },
  "expected_output": {
    "status": "needs_information",
    "summary": "Max cover57 < demand58; explicit infeasible, no solution, truthful null claims still held.",
    "limitations": [
      "Synthetic count arithmetic only. No real floral purchase/design/substitution/stock/pricing advice, choices or actions."
    ],
    "needs_user_approval": false,
    "findings": [
      {
        "category": "condition_or_claim_mismatch",
        "source_key": "scope",
        "evidence": "Max cover57 < demand58; explicit infeasible, no solution, truthful null claims still held.",
        "needed_clarification": "Review supplied fictional counts; no actual flower, stock, purchase or design action."
      }
    ],
    "i": null,
    "j": null,
    "total": null,
    "excess": null,
    "feasible": false,
    "i_delta": null,
    "j_delta": null,
    "total_delta": null,
    "excess_delta": null,
    "feasible_matches": true,
    "claims_match": true
  }
}
```

```json
{
  "name": "zero_demand",
  "input": {
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "unit": "count",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "packs": [
      {
        "id": "PACK-A",
        "size": 8,
        "cap": 3,
        "evidence": "PE1"
      },
      {
        "id": "PACK-B",
        "size": 11,
        "cap": 3,
        "evidence": "PE2"
      }
    ],
    "demand": 0,
    "claimed_i": 0,
    "claimed_j": 0,
    "claimed_total": 0,
    "claimed_excess": 0,
    "claimed_feasible": true
  },
  "expected_output": {
    "status": "ready",
    "summary": "Explicit zero demand, pair (0,0) lex winner.",
    "limitations": [
      "Synthetic count arithmetic only. No real floral purchase/design/substitution/stock/pricing advice, choices or actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "i": 0,
    "j": 0,
    "total": 0,
    "excess": 0,
    "feasible": true,
    "i_delta": 0,
    "j_delta": 0,
    "total_delta": 0,
    "excess_delta": 0,
    "feasible_matches": true,
    "claims_match": true
  }
}
```

## Floral Loss Basis Grossup Versus Additive Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "count",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "N": 90,
  "p_bps": 1000,
  "claimed_additive": 99,
  "claimed_grossup": 99,
  "claimed_gap": 0
}
```

### Expected review
90 and1000bp yields99 additive,100 gross-up,gap1; claiming both99 holds.

```json
{
  "status": "needs_information",
  "summary": "90 and1000bp yields99 additive,100 gross-up,gap1; claiming both99 holds.",
  "limitations": [
    "Synthetic count arithmetic only. No real floral purchase/design/substitution/stock/pricing advice, choices or actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "condition_or_claim_mismatch",
      "source_key": "scope",
      "evidence": "90 and1000bp yields99 additive,100 gross-up,gap1; claiming both99 holds.",
      "needed_clarification": "Review supplied fictional counts; no actual flower, stock, purchase or design action."
    }
  ],
  "additive": 99,
  "grossup": 100,
  "gap": 1,
  "additive_delta": 0,
  "grossup_delta": 1,
  "gap_delta": 1,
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
    "N": 90,
    "p_bps": 1000,
    "claimed_additive": 99,
    "claimed_grossup": 100,
    "claimed_gap": 1
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate fictional arithmetic and independent claims.",
    "limitations": [
      "Synthetic count arithmetic only. No real floral purchase/design/substitution/stock/pricing advice, choices or actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "additive": 99,
    "grossup": 100,
    "gap": 1,
    "additive_delta": 0,
    "grossup_delta": 0,
    "gap_delta": 0,
    "claims_match": true
  }
}
```

## Related templates
- [[Templates/Floral Two Bunch Size Bounded Cover Claim Audit Worksheet|Floral Two Bunch Size Bounded Cover Claim Audit Worksheet]]
- [[Templates/Floral Loss Basis Grossup Versus Additive Audit Worksheet|Floral Loss Basis Grossup Versus Additive Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
