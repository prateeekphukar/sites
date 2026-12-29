# Synthetic Example

All values fabricated. No actual chart, material, purchase or cutting claims.

## Quilt Sequential Border Dimension Provenance

### Baseline
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "unit": "mm",
  "base_width": 1000,
  "base_height": 800,
  "tiers": [
    {
      "tier": "T1",
      "sequence": 1,
      "left": 10,
      "right": 20,
      "top": 30,
      "bottom": 40,
      "claim_width": 1030,
      "claim_height": 870,
      "evidence": "TE1"
    },
    {
      "tier": "T2",
      "sequence": 2,
      "left": 5,
      "right": 15,
      "top": 25,
      "bottom": 35,
      "claim_width": 1050,
      "claim_height": 930,
      "evidence": "TE2"
    }
  ]
}
```

### Expected review
Tier1 1030×870, tier2 1050×930. Alternate wrong tier1 but same final claims fails provenance.

```json
{
  "status": "ready",
  "summary": "Tier1 1030×870, tier2 1050×930. Alternate wrong tier1 but same final claims fails provenance.",
  "limitations": [
    "Synthetic arithmetic only, no actual quilt patterns/art, cutting, material instructions, purchasing or suitability guarantee."
  ],
  "needs_user_approval": false,
  "findings": [],
  "tier_results": [
    {
      "tier": "T1",
      "calculated_width": 1030,
      "calculated_height": 870,
      "width_delta": 0,
      "height_delta": 0
    },
    {
      "tier": "T2",
      "calculated_width": 1050,
      "calculated_height": 930,
      "width_delta": 0,
      "height_delta": 0
    }
  ],
  "final_width": 1050,
  "final_height": 930,
  "claims_match": true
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
    "unit": "mm",
    "base_width": 1000,
    "base_height": 800,
    "tiers": [
      {
        "tier": "T1",
        "sequence": 1,
        "left": 10,
        "right": 20,
        "top": 30,
        "bottom": 40,
        "claim_width": 1000,
        "claim_height": 800,
        "evidence": "TE1"
      },
      {
        "tier": "T2",
        "sequence": 2,
        "left": 5,
        "right": 15,
        "top": 25,
        "bottom": 35,
        "claim_width": 1050,
        "claim_height": 930,
        "evidence": "TE2"
      }
    ]
  },
  "expected_output": {
    "status": "needs_information",
    "summary": "Alternate synthetic counterexample or corrected arithmetic; see exact sample values.",
    "limitations": [
      "Synthetic arithmetic only, no actual quilt patterns/art, cutting, material instructions, purchasing or suitability guarantee."
    ],
    "needs_user_approval": false,
    "findings": [
      {
        "category": "arithmetic_condition_unmet",
        "source_key": "scope",
        "evidence": "Alternate synthetic counterexample or corrected arithmetic; see exact sample values.",
        "needed_clarification": "Review supplied synthetic inputs, no actual material/cutting action."
      }
    ],
    "tier_results": [
      {
        "tier": "T1",
        "calculated_width": 1030,
        "calculated_height": 870,
        "width_delta": 30,
        "height_delta": 70
      },
      {
        "tier": "T2",
        "calculated_width": 1050,
        "calculated_height": 930,
        "width_delta": 0,
        "height_delta": 0
      }
    ],
    "final_width": 1050,
    "final_height": 930,
    "claims_match": false
  }
}
```

## Quilt Block Grid Checkerboard Parity Audit

### Baseline
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "rows": 3,
  "columns": 5,
  "top_left": "B",
  "claimed_a": 8,
  "claimed_b": 7
}
```

### Expected review
3×5 B start => A7 B8; swapped A8 B7 same total but held.

```json
{
  "status": "needs_information",
  "summary": "3×5 B start => A7 B8; swapped A8 B7 same total but held.",
  "limitations": [
    "Synthetic arithmetic only, no actual quilt patterns/art, cutting, material instructions, purchasing or suitability guarantee."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_condition_unmet",
      "source_key": "scope",
      "evidence": "3×5 B start => A7 B8; swapped A8 B7 same total but held.",
      "needed_clarification": "Review supplied synthetic inputs, no actual material/cutting action."
    }
  ],
  "total_cells": 15,
  "calculated_a": 7,
  "calculated_b": 8,
  "a_difference": -1,
  "b_difference": 1,
  "claims_match": false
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
    "rows": 3,
    "columns": 5,
    "top_left": "B",
    "claimed_a": 7,
    "claimed_b": 8
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic counterexample or corrected arithmetic; see exact sample values.",
    "limitations": [
      "Synthetic arithmetic only, no actual quilt patterns/art, cutting, material instructions, purchasing or suitability guarantee."
    ],
    "needs_user_approval": false,
    "findings": [],
    "total_cells": 15,
    "calculated_a": 7,
    "calculated_b": 8,
    "a_difference": 0,
    "b_difference": 0,
    "claims_match": true
  }
}
```

## Quilt Sashing Segment Cornerstone Count Audit

### Baseline
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "rows": 3,
  "columns": 4,
  "claimed_horizontal": 8,
  "claimed_vertical": 9,
  "claimed_cornerstone": 6
}
```

### Expected review
3×4 H8 V9 corners6; 1×1 all zero. Swapped claims same segment total fails individual fields.

```json
{
  "status": "ready",
  "summary": "3×4 H8 V9 corners6; 1×1 all zero. Swapped claims same segment total fails individual fields.",
  "limitations": [
    "Synthetic arithmetic only, no actual quilt patterns/art, cutting, material instructions, purchasing or suitability guarantee."
  ],
  "needs_user_approval": false,
  "findings": [],
  "horizontal": 8,
  "vertical": 9,
  "cornerstones": 6,
  "horizontal_difference": 0,
  "vertical_difference": 0,
  "cornerstone_difference": 0,
  "claims_match": true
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
    "rows": 1,
    "columns": 1,
    "claimed_horizontal": 0,
    "claimed_vertical": 0,
    "claimed_cornerstone": 0
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic counterexample or corrected arithmetic; see exact sample values.",
    "limitations": [
      "Synthetic arithmetic only, no actual quilt patterns/art, cutting, material instructions, purchasing or suitability guarantee."
    ],
    "needs_user_approval": false,
    "findings": [],
    "horizontal": 0,
    "vertical": 0,
    "cornerstones": 0,
    "horizontal_difference": 0,
    "vertical_difference": 0,
    "cornerstone_difference": 0,
    "claims_match": true
  }
}
```

## Related templates
- [[Templates/Quilt Sequential Border Dimension Provenance Worksheet|Quilt Sequential Border Dimension Provenance Worksheet]]
- [[Templates/Quilt Block Grid Checkerboard Parity Audit Worksheet|Quilt Block Grid Checkerboard Parity Audit Worksheet]]
- [[Templates/Quilt Sashing Segment Cornerstone Count Audit Worksheet|Quilt Sashing Segment Cornerstone Count Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
