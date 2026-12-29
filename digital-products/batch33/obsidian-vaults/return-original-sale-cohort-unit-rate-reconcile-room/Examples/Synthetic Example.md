# Synthetic Example

All inputs/outputs fabricated; not actual transaction or eligibility records.

## Return Original Sale Cohort Unit Rate Reconcile

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "window_start": 0,
  "window_end": 10,
  "cutoff": 30,
  "orders": [
    {
      "alias": "A",
      "sale_day": 5,
      "sold_quantity": 5,
      "return_day": 25,
      "return_quantity": 2
    },
    {
      "alias": "B",
      "sale_day": 12,
      "sold_quantity": 7,
      "return_day": 20,
      "return_quantity": 3
    },
    {
      "alias": "C",
      "sale_day": 8,
      "sold_quantity": 3,
      "return_day": 40,
      "return_quantity": 1
    }
  ]
}
```

### Expected review
Cohort sold8, A returned2 by30 =>2500bps; B outside3 even when returned day45, C after cutoff1. Wrong claim8/5/6250 held. Alternate cutoff40 with corrected claim gives3/8=3750bps.

```json
{
  "status": "ready",
  "summary": "Cohort sold8, A returned2 by30 =>2500bps; B outside3 even when returned day45, C after cutoff1. Wrong claim8/5/6250 held. Alternate cutoff40 with corrected claim gives3/8=3750bps.",
  "limitations": [
    "Synthetic bookkeeping minor-unit arithmetic only. No real orders, eligibility/accounting/tax advice, refunds, payments, provider actions or legal claims."
  ],
  "needs_user_approval": false,
  "findings": [],
  "cohort_sold_units": 8,
  "cohort_returned_units": 2,
  "cohort_rate_bps": 2500,
  "outside_cohort_return_units": 3,
  "after_cutoff_cohort_return_units": 1,
  "cohort_order_count": 2
}
```

### Alternate input and expected output
```json
{
  "name": "alternate_positive",
  "input": {
    "scope_alias": "DEMO-A",
    "window_start": 0,
    "window_end": 10,
    "cutoff": 40,
    "orders": [
      {
        "alias": "A",
        "sale_day": 5,
        "sold_quantity": 5,
        "return_day": 25,
        "return_quantity": 2
      },
      {
        "alias": "B",
        "sale_day": 12,
        "sold_quantity": 7,
        "return_day": 20,
        "return_quantity": 3
      },
      {
        "alias": "C",
        "sale_day": 8,
        "sold_quantity": 3,
        "return_day": 40,
        "return_quantity": 1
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
    "cohort_sold_units": 8,
    "cohort_returned_units": 3,
    "cohort_rate_bps": 3750,
    "outside_cohort_return_units": 3,
    "after_cutoff_cohort_return_units": 0,
    "cohort_order_count": 2
  }
}
```

## Return Cash Versus Noncash Recovery Reconcile

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "unit_alias": "UNIT-X",
  "refund": 1000,
  "freight": 200,
  "processing": 100,
  "received_cash_credit": 50,
  "noncash_recovery": 400,
  "claimed_cash_impact": 850,
  "claimed_adjusted_impact": 850
}
```

### Expected review
Cash1250, adjusted850; claiming cash850 gives +400 mismatch despite adjusted correct.

```json
{
  "status": "needs_information",
  "summary": "Cash1250, adjusted850; claiming cash850 gives +400 mismatch despite adjusted correct.",
  "limitations": [
    "Synthetic bookkeeping minor-unit arithmetic only. No real orders, eligibility/accounting/tax advice, refunds, payments, provider actions or legal claims."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_claim_mismatch",
      "source_key": "scope",
      "evidence": "Cash1250, adjusted850; claiming cash850 gives +400 mismatch despite adjusted correct.",
      "needed_clarification": "Review supplied fictional claim data; no actual refund/payment action."
    }
  ],
  "cash_impact": 1250,
  "adjusted_impact": 850,
  "cash_claim_delta": 400,
  "adjusted_claim_delta": 0,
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
    "refund": 1000,
    "freight": 200,
    "processing": 100,
    "received_cash_credit": 50,
    "noncash_recovery": 400,
    "claimed_cash_impact": 1250,
    "claimed_adjusted_impact": 850
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate fictional arithmetic matches explicit supplied claims or changed cutoff.",
    "limitations": [
      "Synthetic bookkeeping minor-unit arithmetic only. No real orders, eligibility/accounting/tax advice, refunds, payments, provider actions or legal claims."
    ],
    "needs_user_approval": false,
    "findings": [],
    "cash_impact": 1250,
    "adjusted_impact": 850,
    "cash_claim_delta": 0,
    "adjusted_claim_delta": 0,
    "claims_match": true
  }
}
```

## Related templates
- [[Templates/Return Original Sale Cohort Unit Rate Reconcile Worksheet|Return Original Sale Cohort Unit Rate Reconcile Worksheet]]
- [[Templates/Return Cash Versus Noncash Recovery Reconcile Worksheet|Return Cash Versus Noncash Recovery Reconcile Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
