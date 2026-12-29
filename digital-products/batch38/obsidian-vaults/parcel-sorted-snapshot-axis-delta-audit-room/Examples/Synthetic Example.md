# Synthetic Example

All aliases/values fabricated. No real measurement, carrier, fee, shipment or dispute claims.

## Parcel Sorted Snapshot Axis Delta Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "mm",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "snapshots": [
    {
      "id": "S-A",
      "evidence": "SE1",
      "scope_alias": "DEMO-A",
      "revision": "V1",
      "unit": "mm",
      "axes": [
        100,
        200,
        300
      ]
    },
    {
      "id": "S-B",
      "evidence": "SE2",
      "scope_alias": "DEMO-A",
      "revision": "V1",
      "unit": "mm",
      "axes": [
        302,
        199,
        101
      ]
    }
  ],
  "tolerance": 2,
  "claimed_deltas": [
    1,
    1,
    2
  ],
  "claimed_max_delta": 2,
  "claimed_within": true
}
```

### Expected review
Sorted B101,199,302 versus100,200,300 =>1,1,2 max2, tolerance2 passes; tolerance1 holds even accurate flag false.

```json
{
  "status": "ready",
  "summary": "Sorted B101,199,302 versus100,200,300 =>1,1,2 max2, tolerance2 passes; tolerance1 holds even accurate flag false.",
  "limitations": [
    "Fictional parcel record arithmetic only; no real measurements, carrier rules, proxy/rates, fees, actual shipment, packing or dispute advice/actions."
  ],
  "needs_user_approval": false,
  "findings": [],
  "sorted_a": [
    100,
    200,
    300
  ],
  "sorted_b": [
    101,
    199,
    302
  ],
  "paired_abs_deltas": [
    1,
    1,
    2
  ],
  "max_delta": 2,
  "within_tolerance": true,
  "delta_claim_differences": [
    0,
    0,
    0
  ],
  "max_claim_difference": 0,
  "flag_matches": true,
  "claims_match": true
}
```

### Alternate or corrected claims
```json
{
  "name": "corrected_or_alternate",
  "input": {
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "unit": "mm",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "snapshots": [
      {
        "id": "S-A",
        "evidence": "SE1",
        "scope_alias": "DEMO-A",
        "revision": "V1",
        "unit": "mm",
        "axes": [
          100,
          200,
          300
        ]
      },
      {
        "id": "S-B",
        "evidence": "SE2",
        "scope_alias": "DEMO-A",
        "revision": "V1",
        "unit": "mm",
        "axes": [
          302,
          199,
          101
        ]
      }
    ],
    "tolerance": 1,
    "claimed_deltas": [
      1,
      1,
      2
    ],
    "claimed_max_delta": 2,
    "claimed_within": false
  },
  "expected_output": {
    "status": "needs_information",
    "summary": "Alternate synthetic record arithmetic and independent claim comparison.",
    "limitations": [
      "Fictional parcel record arithmetic only; no real measurements, carrier rules, proxy/rates, fees, actual shipment, packing or dispute advice/actions."
    ],
    "needs_user_approval": false,
    "findings": [
      {
        "category": "arithmetic_or_claim_mismatch",
        "source_key": "scope",
        "evidence": "Alternate synthetic record arithmetic and independent claim comparison.",
        "needed_clarification": "Resolve supplied synthetic record claims only; no carrier or shipment action."
      }
    ],
    "sorted_a": [
      100,
      200,
      300
    ],
    "sorted_b": [
      101,
      199,
      302
    ],
    "paired_abs_deltas": [
      1,
      1,
      2
    ],
    "max_delta": 2,
    "within_tolerance": false,
    "delta_claim_differences": [
      0,
      0,
      0
    ],
    "max_claim_difference": 0,
    "flag_matches": true,
    "claims_match": true
  }
}
```

## Parcel Volume Interval Threshold Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "mm",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "lower": {
    "x": 10,
    "y": 20,
    "z": 30
  },
  "upper": {
    "x": 11,
    "y": 21,
    "z": 31
  },
  "threshold": 6500,
  "claimed_min": 6000,
  "claimed_max": 7161,
  "claimed_classification": "BELOW"
}
```

### Expected review
Min6000 max7161 threshold6500 => STRADDLES; claimed BELOW held despite correct numeric bounds.

```json
{
  "status": "needs_information",
  "summary": "Min6000 max7161 threshold6500 => STRADDLES; claimed BELOW held despite correct numeric bounds.",
  "limitations": [
    "Fictional parcel record arithmetic only; no real measurements, carrier rules, proxy/rates, fees, actual shipment, packing or dispute advice/actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_or_claim_mismatch",
      "source_key": "scope",
      "evidence": "Min6000 max7161 threshold6500 => STRADDLES; claimed BELOW held despite correct numeric bounds.",
      "needed_clarification": "Resolve supplied synthetic record claims only; no carrier or shipment action."
    }
  ],
  "min_volume": 6000,
  "max_volume": 7161,
  "classification": "STRADDLES",
  "min_delta": 0,
  "max_delta": 0,
  "classification_matches": false,
  "claims_match": false
}
```

### Alternate or corrected claims
```json
{
  "name": "corrected_or_alternate",
  "input": {
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "unit": "mm",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "lower": {
      "x": 10,
      "y": 20,
      "z": 30
    },
    "upper": {
      "x": 11,
      "y": 21,
      "z": 31
    },
    "threshold": 6500,
    "claimed_min": 6000,
    "claimed_max": 7161,
    "claimed_classification": "STRADDLES"
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic record arithmetic and independent claim comparison.",
    "limitations": [
      "Fictional parcel record arithmetic only; no real measurements, carrier rules, proxy/rates, fees, actual shipment, packing or dispute advice/actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "min_volume": 6000,
    "max_volume": 7161,
    "classification": "STRADDLES",
    "min_delta": 0,
    "max_delta": 0,
    "classification_matches": true,
    "claims_match": true
  }
}
```

## Related templates
- [[Templates/Parcel Sorted Snapshot Axis Delta Audit Worksheet|Parcel Sorted Snapshot Axis Delta Audit Worksheet]]
- [[Templates/Parcel Volume Interval Threshold Audit Worksheet|Parcel Volume Interval Threshold Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
