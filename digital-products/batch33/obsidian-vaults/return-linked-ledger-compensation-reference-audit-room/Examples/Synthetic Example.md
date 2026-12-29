# Synthetic Example

All inputs/outputs fabricated; not actual transaction or eligibility records.

## Return Linked Ledger Compensation Reference Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "unit_alias": "UNIT-X",
  "settled": [
    {
      "alias": "S1",
      "scope_alias": "DEMO-A",
      "unit_alias": "UNIT-X",
      "sequence": 1,
      "amount": 100,
      "claimed_net": 60
    },
    {
      "alias": "S2",
      "scope_alias": "DEMO-A",
      "unit_alias": "UNIT-X",
      "sequence": 2,
      "amount": 60,
      "claimed_net": 60
    }
  ],
  "compensation": {
    "alias": "COMP-A",
    "linked_original": "S2",
    "scope_alias": "DEMO-A",
    "unit_alias": "UNIT-X",
    "sequence": 3,
    "amount": 40
  }
}
```

### Expected review
S1=100 unchanged, S2=60−40=20, sum120. Wrong60/60 sum120 hides linkage; held.

```json
{
  "status": "needs_information",
  "summary": "S1=100 unchanged, S2=60−40=20, sum120. Wrong60/60 sum120 hides linkage; held.",
  "limitations": [
    "Synthetic bookkeeping minor-unit arithmetic only. No real orders, eligibility/accounting/tax advice, refunds, payments, provider actions or legal claims."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_claim_mismatch",
      "source_key": "scope",
      "evidence": "S1=100 unchanged, S2=60−40=20, sum120. Wrong60/60 sum120 hides linkage; held.",
      "needed_clarification": "Review supplied fictional claim data; no actual refund/payment action."
    }
  ],
  "settled_results": [
    {
      "alias": "S1",
      "expected_net": 100,
      "claimed_net": 60,
      "delta": 40
    },
    {
      "alias": "S2",
      "expected_net": 20,
      "claimed_net": 60,
      "delta": -40
    }
  ],
  "combined_net": 120,
  "claimed_combined_net": 120,
  "claims_match": false
}
```

### Alternate input and expected output
```json
{
  "name": "alternate_positive",
  "input": {
    "scope_alias": "DEMO-A",
    "unit_alias": "UNIT-X",
    "settled": [
      {
        "alias": "S1",
        "scope_alias": "DEMO-A",
        "unit_alias": "UNIT-X",
        "sequence": 1,
        "amount": 100,
        "claimed_net": 100
      },
      {
        "alias": "S2",
        "scope_alias": "DEMO-A",
        "unit_alias": "UNIT-X",
        "sequence": 2,
        "amount": 60,
        "claimed_net": 20
      }
    ],
    "compensation": {
      "alias": "COMP-A",
      "linked_original": "S2",
      "scope_alias": "DEMO-A",
      "unit_alias": "UNIT-X",
      "sequence": 3,
      "amount": 40
    }
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate fictional arithmetic matches explicit supplied claims or changed cutoff.",
    "limitations": [
      "Synthetic bookkeeping minor-unit arithmetic only. No real orders, eligibility/accounting/tax advice, refunds, payments, provider actions or legal claims."
    ],
    "needs_user_approval": false,
    "findings": [],
    "settled_results": [
      {
        "alias": "S1",
        "expected_net": 100,
        "claimed_net": 100,
        "delta": 0
      },
      {
        "alias": "S2",
        "expected_net": 20,
        "claimed_net": 20,
        "delta": 0
      }
    ],
    "combined_net": 120,
    "claimed_combined_net": 120,
    "claims_match": true
  }
}
```

## Return Split Tender Origin Cap Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "tenders": [
    {
      "alias": "T-A",
      "capture": 60,
      "prior_settled": 50,
      "later_recorded": 20
    },
    {
      "alias": "T-B",
      "capture": 40,
      "prior_settled": 0,
      "later_recorded": 10
    }
  ]
}
```

### Expected review
Origins remaining10/40; later20/10 excess10 on first; pooled remaining50 vs30 passes diagnostic only. Later10/20 per-origin pass.

```json
{
  "status": "needs_information",
  "summary": "Origins remaining10/40; later20/10 excess10 on first; pooled remaining50 vs30 passes diagnostic only. Later10/20 per-origin pass.",
  "limitations": [
    "Synthetic bookkeeping minor-unit arithmetic only. No real orders, eligibility/accounting/tax advice, refunds, payments, provider actions or legal claims."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_claim_mismatch",
      "source_key": "scope",
      "evidence": "Origins remaining10/40; later20/10 excess10 on first; pooled remaining50 vs30 passes diagnostic only. Later10/20 per-origin pass.",
      "needed_clarification": "Review supplied fictional claim data; no actual refund/payment action."
    }
  ],
  "tenders": [
    {
      "alias": "T-A",
      "remaining": 10,
      "later_recorded": 20,
      "excess": 10
    },
    {
      "alias": "T-B",
      "remaining": 40,
      "later_recorded": 10,
      "excess": 0
    }
  ],
  "pooled_remaining": 50,
  "pooled_later": 30,
  "pooled_headroom": 20,
  "per_tender_gate": false,
  "pooled_gate": true
}
```

### Alternate input and expected output
```json
{
  "name": "alternate_positive",
  "input": {
    "scope_alias": "DEMO-A",
    "tenders": [
      {
        "alias": "T-A",
        "capture": 60,
        "prior_settled": 50,
        "later_recorded": 10
      },
      {
        "alias": "T-B",
        "capture": 40,
        "prior_settled": 0,
        "later_recorded": 20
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
    "tenders": [
      {
        "alias": "T-A",
        "remaining": 10,
        "later_recorded": 10,
        "excess": 0
      },
      {
        "alias": "T-B",
        "remaining": 40,
        "later_recorded": 20,
        "excess": 0
      }
    ],
    "pooled_remaining": 50,
    "pooled_later": 30,
    "pooled_headroom": 20,
    "per_tender_gate": true,
    "pooled_gate": true
  }
}
```

## Related templates
- [[Templates/Return Linked Ledger Compensation Reference Audit Worksheet|Return Linked Ledger Compensation Reference Audit Worksheet]]
- [[Templates/Return Split Tender Origin Cap Audit Worksheet|Return Split Tender Origin Cap Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
