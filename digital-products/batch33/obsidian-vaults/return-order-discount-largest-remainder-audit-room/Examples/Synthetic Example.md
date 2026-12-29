# Synthetic Example

All inputs/outputs fabricated; not actual transaction or eligibility records.

## Return Order Discount Largest Remainder Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "discount": 2,
  "lines": [
    {
      "alias": "A",
      "gross": 100,
      "priority": 1,
      "claimed_discount": 0
    },
    {
      "alias": "B",
      "gross": 100,
      "priority": 2,
      "claimed_discount": 1
    },
    {
      "alias": "C",
      "gross": 100,
      "priority": 3,
      "claimed_discount": 1
    }
  ]
}
```

### Expected review
100 each D2 => base0 all, remainder200 all; expected1,1,0, claimed0,1,1 wrong. 100/200/300 D7 gives1,2,4.

```json
{
  "status": "needs_information",
  "summary": "100 each D2 => base0 all, remainder200 all; expected1,1,0, claimed0,1,1 wrong. 100/200/300 D7 gives1,2,4.",
  "limitations": [
    "Synthetic bookkeeping minor-unit arithmetic only. No real orders, eligibility/accounting/tax advice, refunds, payments, provider actions or legal claims."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_claim_mismatch",
      "source_key": "scope",
      "evidence": "100 each D2 => base0 all, remainder200 all; expected1,1,0, claimed0,1,1 wrong. 100/200/300 D7 gives1,2,4.",
      "needed_clarification": "Review supplied fictional claim data; no actual refund/payment action."
    }
  ],
  "gross_total": 300,
  "allocated_discount_total": 2,
  "net_total": 298,
  "remaining_after_floors": 2,
  "lines": [
    {
      "alias": "A",
      "base_floor": 0,
      "remainder": 200,
      "expected_discount": 1,
      "net": 99,
      "claim_delta": 1
    },
    {
      "alias": "B",
      "base_floor": 0,
      "remainder": 200,
      "expected_discount": 1,
      "net": 99,
      "claim_delta": 0
    },
    {
      "alias": "C",
      "base_floor": 0,
      "remainder": 200,
      "expected_discount": 0,
      "net": 100,
      "claim_delta": -1
    }
  ],
  "claims_match": false
}
```

### Alternate input and expected output
```json
{
  "name": "alternate_positive",
  "input": {
    "scope_alias": "DEMO-A",
    "discount": 7,
    "lines": [
      {
        "alias": "A",
        "gross": 100,
        "priority": 1,
        "claimed_discount": 1
      },
      {
        "alias": "B",
        "gross": 200,
        "priority": 2,
        "claimed_discount": 2
      },
      {
        "alias": "C",
        "gross": 300,
        "priority": 3,
        "claimed_discount": 4
      }
    ]
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate fictional arithmetic matches explicit supplied claims or changed cutoff.",
    "limitations": [
      "Synthetic bookkeeping minor-unit arithmetic only. No real orders, eligibility/accounting/tax advice, refunds, payments, provider actions or legal claims."
    ],
    "needs_user_approval": false,
    "findings": [],
    "gross_total": 600,
    "allocated_discount_total": 7,
    "net_total": 593,
    "remaining_after_floors": 1,
    "lines": [
      {
        "alias": "A",
        "base_floor": 1,
        "remainder": 100,
        "expected_discount": 1,
        "net": 99,
        "claim_delta": 0
      },
      {
        "alias": "B",
        "base_floor": 2,
        "remainder": 200,
        "expected_discount": 2,
        "net": 198,
        "claim_delta": 0
      },
      {
        "alias": "C",
        "base_floor": 3,
        "remainder": 300,
        "expected_discount": 4,
        "net": 296,
        "claim_delta": 0
      }
    ],
    "claims_match": true
  }
}
```

## Return Partial Quantity Cumulative Minor Unit Allocation

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "original_net": 100,
  "original_quantity": 3,
  "events": [
    {
      "alias": "R1",
      "sequence": 1,
      "quantity": 1,
      "claimed_minor_units": 33
    },
    {
      "alias": "R2",
      "sequence": 2,
      "quantity": 2,
      "claimed_minor_units": 66
    }
  ]
}
```

### Expected review
100×1/3 floor33, cumulative100 for 3, second67, claimed66 mismatch+1.

```json
{
  "status": "needs_information",
  "summary": "100×1/3 floor33, cumulative100 for 3, second67, claimed66 mismatch+1.",
  "limitations": [
    "Synthetic bookkeeping minor-unit arithmetic only. No real orders, eligibility/accounting/tax advice, refunds, payments, provider actions or legal claims."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_claim_mismatch",
      "source_key": "scope",
      "evidence": "100×1/3 floor33, cumulative100 for 3, second67, claimed66 mismatch+1.",
      "needed_clarification": "Review supplied fictional claim data; no actual refund/payment action."
    }
  ],
  "first_expected": 33,
  "second_expected": 67,
  "cumulative_expected": 100,
  "unallocated_minor_units": 0,
  "first_delta": 0,
  "second_delta": 1,
  "claims_match": false
}
```

### Alternate input and expected output
```json
{
  "name": "alternate_positive",
  "input": {
    "scope_alias": "DEMO-A",
    "original_net": 100,
    "original_quantity": 3,
    "events": [
      {
        "alias": "R1",
        "sequence": 1,
        "quantity": 1,
        "claimed_minor_units": 33
      },
      {
        "alias": "R2",
        "sequence": 2,
        "quantity": 2,
        "claimed_minor_units": 67
      }
    ]
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate fictional arithmetic matches explicit supplied claims or changed cutoff.",
    "limitations": [
      "Synthetic bookkeeping minor-unit arithmetic only. No real orders, eligibility/accounting/tax advice, refunds, payments, provider actions or legal claims."
    ],
    "needs_user_approval": false,
    "findings": [],
    "first_expected": 33,
    "second_expected": 67,
    "cumulative_expected": 100,
    "unallocated_minor_units": 0,
    "first_delta": 0,
    "second_delta": 0,
    "claims_match": true
  }
}
```

## Related templates
- [[Templates/Return Order Discount Largest Remainder Audit Worksheet|Return Order Discount Largest Remainder Audit Worksheet]]
- [[Templates/Return Partial Quantity Cumulative Minor Unit Allocation Worksheet|Return Partial Quantity Cumulative Minor Unit Allocation Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
