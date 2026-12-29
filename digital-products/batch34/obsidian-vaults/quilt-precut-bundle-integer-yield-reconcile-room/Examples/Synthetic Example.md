# Synthetic Example

All values fabricated. No actual chart, material, purchase or cutting claims.

## Quilt Precut Bundle Integer Yield Reconcile

### Baseline
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "components": [
    {
      "alias": "COMP-A",
      "stock": 11,
      "required_per_bundle": 2,
      "claimed_leftover": 5,
      "evidence": "CE1"
    },
    {
      "alias": "COMP-B",
      "stock": 9,
      "required_per_bundle": 3,
      "claimed_leftover": 0,
      "evidence": "CE2"
    },
    {
      "alias": "COMP-C",
      "stock": 17,
      "required_per_bundle": 4,
      "claimed_leftover": 5,
      "evidence": "CE3"
    }
  ],
  "claimed_capacity": 3,
  "target_bundles": 4
}
```

### Expected review
Floors5,3,4 =>3 complete bundles, leftovers5/0/5. Claims exact but target4 shortfall1; target3 passes.

```json
{
  "status": "needs_information",
  "summary": "Floors5,3,4 =>3 complete bundles, leftovers5/0/5. Claims exact but target4 shortfall1; target3 passes.",
  "limitations": [
    "Synthetic arithmetic only, no actual quilt patterns/art, cutting, material instructions, purchasing or suitability guarantee."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_condition_unmet",
      "source_key": "scope",
      "evidence": "Floors5,3,4 =>3 complete bundles, leftovers5/0/5. Claims exact but target4 shortfall1; target3 passes.",
      "needed_clarification": "Review supplied synthetic inputs, no actual material/cutting action."
    }
  ],
  "components": [
    {
      "alias": "COMP-A",
      "individual_floor": 5,
      "leftover": 5,
      "leftover_delta": 0
    },
    {
      "alias": "COMP-B",
      "individual_floor": 3,
      "leftover": 0,
      "leftover_delta": 0
    },
    {
      "alias": "COMP-C",
      "individual_floor": 4,
      "leftover": 5,
      "leftover_delta": 0
    }
  ],
  "capacity": 3,
  "capacity_claim_delta": 0,
  "target_shortfall": 1,
  "claims_match": true,
  "target_meets": false
}
```

### Alternate counterexample or corrected example
```json
{
  "name": "alternate_counterexample_or_corrected",
  "input": {
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "components": [
      {
        "alias": "COMP-A",
        "stock": 11,
        "required_per_bundle": 2,
        "claimed_leftover": 5,
        "evidence": "CE1"
      },
      {
        "alias": "COMP-B",
        "stock": 9,
        "required_per_bundle": 3,
        "claimed_leftover": 0,
        "evidence": "CE2"
      },
      {
        "alias": "COMP-C",
        "stock": 17,
        "required_per_bundle": 4,
        "claimed_leftover": 5,
        "evidence": "CE3"
      }
    ],
    "claimed_capacity": 3,
    "target_bundles": 3
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic counterexample or corrected arithmetic; see exact sample values.",
    "limitations": [
      "Synthetic arithmetic only, no actual quilt patterns/art, cutting, material instructions, purchasing or suitability guarantee."
    ],
    "needs_user_approval": false,
    "findings": [],
    "components": [
      {
        "alias": "COMP-A",
        "individual_floor": 5,
        "leftover": 5,
        "leftover_delta": 0
      },
      {
        "alias": "COMP-B",
        "individual_floor": 3,
        "leftover": 0,
        "leftover_delta": 0
      },
      {
        "alias": "COMP-C",
        "individual_floor": 4,
        "leftover": 5,
        "leftover_delta": 0
      }
    ],
    "capacity": 3,
    "capacity_claim_delta": 0,
    "target_shortfall": 0,
    "claims_match": true,
    "target_meets": true
  }
}
```

## Related templates
- [[Templates/Quilt Precut Bundle Integer Yield Reconcile Worksheet|Quilt Precut Bundle Integer Yield Reconcile Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
