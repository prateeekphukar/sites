# Synthetic Example

All aliases/values fabricated. No real measurement, carrier, fee, shipment or dispute claims.

## Parcel Outer Axis Grid Volume Claim Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "mm",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "x": 101,
  "y": 203,
  "z": 299,
  "step": 10,
  "claimed_raw_volume": 6130397,
  "claimed_grid_volume": 6930000,
  "claimed_delta": 799600
}
```

### Expected review
Raw6130397, grid6930000, delta799603; delta claimed799600 held by3.

```json
{
  "status": "needs_information",
  "summary": "Raw6130397, grid6930000, delta799603; delta claimed799600 held by3.",
  "limitations": [
    "Fictional parcel record arithmetic only; no real measurements, carrier rules, proxy/rates, fees, actual shipment, packing or dispute advice/actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_or_claim_mismatch",
      "source_key": "scope",
      "evidence": "Raw6130397, grid6930000, delta799603; delta claimed799600 held by3.",
      "needed_clarification": "Resolve supplied synthetic record claims only; no carrier or shipment action."
    }
  ],
  "rounded_x": 110,
  "rounded_y": 210,
  "rounded_z": 300,
  "raw_volume": 6130397,
  "grid_volume": 6930000,
  "delta_volume": 799603,
  "raw_claim_delta": 0,
  "grid_claim_delta": 0,
  "delta_claim_delta": 3,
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
    "x": 101,
    "y": 203,
    "z": 299,
    "step": 10,
    "claimed_raw_volume": 6130397,
    "claimed_grid_volume": 6930000,
    "claimed_delta": 799603
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic record arithmetic and independent claim comparison.",
    "limitations": [
      "Fictional parcel record arithmetic only; no real measurements, carrier rules, proxy/rates, fees, actual shipment, packing or dispute advice/actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "rounded_x": 110,
    "rounded_y": 210,
    "rounded_z": 300,
    "raw_volume": 6130397,
    "grid_volume": 6930000,
    "delta_volume": 799603,
    "raw_claim_delta": 0,
    "grid_claim_delta": 0,
    "delta_claim_delta": 0,
    "claims_match": true
  }
}
```

## Parcel Sorted Axis Length Girth Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "mm",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "x": 210,
  "y": 100,
  "z": 300,
  "claimed_longest": 210,
  "claimed_girth": 800,
  "claimed_total": 1010
}
```

### Expected review
Longest300, girth2×(210+100)=620, total920. First-axis assumption claims210/800/1010 held.

```json
{
  "status": "needs_information",
  "summary": "Longest300, girth2×(210+100)=620, total920. First-axis assumption claims210/800/1010 held.",
  "limitations": [
    "Fictional parcel record arithmetic only; no real measurements, carrier rules, proxy/rates, fees, actual shipment, packing or dispute advice/actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_or_claim_mismatch",
      "source_key": "scope",
      "evidence": "Longest300, girth2×(210+100)=620, total920. First-axis assumption claims210/800/1010 held.",
      "needed_clarification": "Resolve supplied synthetic record claims only; no carrier or shipment action."
    }
  ],
  "longest": 300,
  "girth": 620,
  "length_plus_girth": 920,
  "longest_delta": 90,
  "girth_delta": -180,
  "total_delta": -90,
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
    "x": 210,
    "y": 100,
    "z": 300,
    "claimed_longest": 300,
    "claimed_girth": 620,
    "claimed_total": 920
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic record arithmetic and independent claim comparison.",
    "limitations": [
      "Fictional parcel record arithmetic only; no real measurements, carrier rules, proxy/rates, fees, actual shipment, packing or dispute advice/actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "longest": 300,
    "girth": 620,
    "length_plus_girth": 920,
    "longest_delta": 0,
    "girth_delta": 0,
    "total_delta": 0,
    "claims_match": true
  }
}
```

## Related templates
- [[Templates/Parcel Outer Axis Grid Volume Claim Audit Worksheet|Parcel Outer Axis Grid Volume Claim Audit Worksheet]]
- [[Templates/Parcel Sorted Axis Length Girth Audit Worksheet|Parcel Sorted Axis Length Girth Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
