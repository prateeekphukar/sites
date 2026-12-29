# Synthetic Example

All aliases/values fabricated. No real measurement, carrier, fee, shipment or dispute claims.

## Parcel Parent Child Gross Aggregation Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "g",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "parents": [
    {
      "alias": "P-A",
      "gross": 1000,
      "evidence": "PE1",
      "children": [
        {
          "alias": "C1",
          "gross": 300,
          "evidence": "CE1"
        },
        {
          "alias": "C2",
          "gross": 400,
          "evidence": "CE2"
        }
      ]
    },
    {
      "alias": "P-B",
      "gross": 800,
      "evidence": "PE2",
      "children": [
        {
          "alias": "C3",
          "gross": 200,
          "evidence": "CE3"
        },
        {
          "alias": "C4",
          "gross": 300,
          "evidence": "CE4"
        }
      ]
    }
  ],
  "claimed_residual_a": 300,
  "claimed_residual_b": 300,
  "claimed_parent_total": 1800,
  "claimed_mixed_total": 3000,
  "claimed_double_count": 0
}
```

### Expected review
Residuals300/300; parent-only1800, mixed3000, double count1200. Claim0 for double count held.

```json
{
  "status": "needs_information",
  "summary": "Residuals300/300; parent-only1800, mixed3000, double count1200. Claim0 for double count held.",
  "limitations": [
    "Fictional parcel record arithmetic only; no real measurements, carrier rules, proxy/rates, fees, actual shipment, packing or dispute advice/actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_or_claim_mismatch",
      "source_key": "scope",
      "evidence": "Residuals300/300; parent-only1800, mixed3000, double count1200. Claim0 for double count held.",
      "needed_clarification": "Resolve supplied synthetic record claims only; no carrier or shipment action."
    }
  ],
  "residual_a": 300,
  "residual_b": 300,
  "parent_only_total": 1800,
  "mixed_total": 3000,
  "double_count": 1200,
  "claim_deltas": {
    "residual_a": 0,
    "residual_b": 0,
    "parent_total": 0,
    "mixed_total": 0,
    "double_count": 1200
  },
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
    "unit": "g",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "parents": [
      {
        "alias": "P-A",
        "gross": 1000,
        "evidence": "PE1",
        "children": [
          {
            "alias": "C1",
            "gross": 300,
            "evidence": "CE1"
          },
          {
            "alias": "C2",
            "gross": 400,
            "evidence": "CE2"
          }
        ]
      },
      {
        "alias": "P-B",
        "gross": 800,
        "evidence": "PE2",
        "children": [
          {
            "alias": "C3",
            "gross": 200,
            "evidence": "CE3"
          },
          {
            "alias": "C4",
            "gross": 300,
            "evidence": "CE4"
          }
        ]
      }
    ],
    "claimed_residual_a": 300,
    "claimed_residual_b": 300,
    "claimed_parent_total": 1800,
    "claimed_mixed_total": 3000,
    "claimed_double_count": 1200
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic record arithmetic and independent claim comparison.",
    "limitations": [
      "Fictional parcel record arithmetic only; no real measurements, carrier rules, proxy/rates, fees, actual shipment, packing or dispute advice/actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "residual_a": 300,
    "residual_b": 300,
    "parent_only_total": 1800,
    "mixed_total": 3000,
    "double_count": 1200,
    "claim_deltas": {
      "residual_a": 0,
      "residual_b": 0,
      "parent_total": 0,
      "mixed_total": 0,
      "double_count": 0
    },
    "claims_match": true
  }
}
```

## Parcel Piece Versus Group Max Claim Audit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "UNIT-X",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "parcels": [
    {
      "alias": "P-A",
      "actual": 8,
      "proxy": 3,
      "evidence": "PE1"
    },
    {
      "alias": "P-B",
      "actual": 2,
      "proxy": 9,
      "evidence": "PE2"
    }
  ],
  "claimed_piece_max_sum": 12,
  "claimed_group_max": 12,
  "claimed_gap": 0
}
```

### Expected review
P=max(8,3)+max(2,9)=17, G=max(10,12)=12, gap5; pooled12 cannot substitute.

```json
{
  "status": "needs_information",
  "summary": "P=max(8,3)+max(2,9)=17, G=max(10,12)=12, gap5; pooled12 cannot substitute.",
  "limitations": [
    "Fictional parcel record arithmetic only; no real measurements, carrier rules, proxy/rates, fees, actual shipment, packing or dispute advice/actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_or_claim_mismatch",
      "source_key": "scope",
      "evidence": "P=max(8,3)+max(2,9)=17, G=max(10,12)=12, gap5; pooled12 cannot substitute.",
      "needed_clarification": "Resolve supplied synthetic record claims only; no carrier or shipment action."
    }
  ],
  "piece_max_sum": 17,
  "group_max": 12,
  "gap": 5,
  "piece_claim_delta": 5,
  "group_claim_delta": 0,
  "gap_claim_delta": 5,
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
    "unit": "UNIT-X",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "parcels": [
      {
        "alias": "P-A",
        "actual": 8,
        "proxy": 3,
        "evidence": "PE1"
      },
      {
        "alias": "P-B",
        "actual": 2,
        "proxy": 9,
        "evidence": "PE2"
      }
    ],
    "claimed_piece_max_sum": 17,
    "claimed_group_max": 12,
    "claimed_gap": 5
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic record arithmetic and independent claim comparison.",
    "limitations": [
      "Fictional parcel record arithmetic only; no real measurements, carrier rules, proxy/rates, fees, actual shipment, packing or dispute advice/actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "piece_max_sum": 17,
    "group_max": 12,
    "gap": 5,
    "piece_claim_delta": 0,
    "group_claim_delta": 0,
    "gap_claim_delta": 0,
    "claims_match": true
  }
}
```

## Related templates
- [[Templates/Parcel Parent Child Gross Aggregation Audit Worksheet|Parcel Parent Child Gross Aggregation Audit Worksheet]]
- [[Templates/Parcel Piece Versus Group Max Claim Audit Worksheet|Parcel Piece Versus Group Max Claim Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
