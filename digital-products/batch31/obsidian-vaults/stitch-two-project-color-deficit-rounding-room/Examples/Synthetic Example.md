# Synthetic Example

All values invented and bounded. No actual chart, material or buying/cutting claims.

## Stitch Two Project Color Deficit Rounding

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "project_a": "PROJ-A",
  "project_b": "PROJ-B",
  "colors": [
    {
      "color": "COLOR-A",
      "required_a_mm": 60,
      "required_b_mm": 60,
      "stock_mm": 100,
      "capacity_mm": 100
    },
    {
      "color": "COLOR-B",
      "required_a_mm": 70,
      "required_b_mm": 30,
      "stock_mm": 80,
      "capacity_mm": 100
    }
  ]
}
```

### Expected review
Deficits20+20=40; 1 pack each =2, equal-cap pooled lower bound1. Stock A120 makes only B deficit20, pack1.

```json
{
  "status": "ready",
  "summary": "Deficits20+20=40; 1 pack each =2, equal-cap pooled lower bound1. Stock A120 makes only B deficit20, pack1.",
  "limitations": [
    "Synthetic supplied arithmetic only. No actual chart, pattern, protected brands, advice on selection, cutting, purchase, material suitability or real action."
  ],
  "needs_user_approval": false,
  "findings": [],
  "color_results": [
    {
      "color": "COLOR-A",
      "combined_required_mm": 120,
      "deficit_mm": 20,
      "pack_count": 1
    },
    {
      "color": "COLOR-B",
      "combined_required_mm": 100,
      "deficit_mm": 20,
      "pack_count": 1
    }
  ],
  "total_deficit_mm": 40,
  "per_color_pack_count": 2,
  "pooled_lower_bound": 1,
  "equal_capacity": true
}
```

### Alternate input and output
```json
{
  "name": "alternate_positive",
  "input": {
    "scope_alias": "DEMO-A",
    "project_a": "PROJ-A",
    "project_b": "PROJ-B",
    "colors": [
      {
        "color": "COLOR-A",
        "required_a_mm": 60,
        "required_b_mm": 60,
        "stock_mm": 120,
        "capacity_mm": 100
      },
      {
        "color": "COLOR-B",
        "required_a_mm": 70,
        "required_b_mm": 30,
        "stock_mm": 80,
        "capacity_mm": 100
      }
    ]
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic bounded arithmetic example.",
    "limitations": [
      "Synthetic supplied arithmetic only. No actual chart, pattern, protected brands, advice on selection, cutting, purchase, material suitability or real action."
    ],
    "needs_user_approval": false,
    "findings": [],
    "color_results": [
      {
        "color": "COLOR-A",
        "combined_required_mm": 120,
        "deficit_mm": 0,
        "pack_count": 0
      },
      {
        "color": "COLOR-B",
        "combined_required_mm": 100,
        "deficit_mm": 20,
        "pack_count": 1
      }
    ],
    "total_deficit_mm": 20,
    "per_color_pack_count": 1,
    "pooled_lower_bound": 1,
    "equal_capacity": true
  }
}
```

## Stitch Thread Lot Single Source Capacity

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "color_alias": "COLOR-A",
  "unit": "mm",
  "lot_a": {
    "alias": "LOT-A",
    "unreserved": 60
  },
  "lot_b": {
    "alias": "LOT-B",
    "unreserved": 40
  },
  "need": 80,
  "single_source_required": "YES"
}
```

### Expected review
60+40 need80: YES max60 => shortfall20 hold despite combined100; NO combined enough passes; 80+40 YES candidate1.

```json
{
  "status": "needs_information",
  "summary": "60+40 need80: YES max60 => shortfall20 hold despite combined100; NO combined enough passes; 80+40 YES candidate1.",
  "limitations": [
    "Synthetic supplied arithmetic only. No actual chart, pattern, protected brands, advice on selection, cutting, purchase, material suitability or real action."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_condition_unmet",
      "source_key": "scope",
      "evidence": "60+40 need80: YES max60 => shortfall20 hold despite combined100; NO combined enough passes; 80+40 YES candidate1.",
      "needed_clarification": "Review supplied fictional numbers; no actual cutting, shopping or selection action."
    }
  ],
  "combined_unreserved": 100,
  "largest_single_lot": 60,
  "single_source_candidate_count": 0,
  "pooled_shortfall": 0,
  "single_source_shortfall": 20,
  "policy_shortfall": 20,
  "capacity_met": false
}
```

### Alternate input and output
```json
{
  "name": "alternate_positive",
  "input": {
    "scope_alias": "DEMO-A",
    "color_alias": "COLOR-A",
    "unit": "mm",
    "lot_a": {
      "alias": "LOT-A",
      "unreserved": 60
    },
    "lot_b": {
      "alias": "LOT-B",
      "unreserved": 40
    },
    "need": 80,
    "single_source_required": "NO"
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic bounded arithmetic example.",
    "limitations": [
      "Synthetic supplied arithmetic only. No actual chart, pattern, protected brands, advice on selection, cutting, purchase, material suitability or real action."
    ],
    "needs_user_approval": false,
    "findings": [],
    "combined_unreserved": 100,
    "largest_single_lot": 60,
    "single_source_candidate_count": 0,
    "pooled_shortfall": 0,
    "single_source_shortfall": 20,
    "policy_shortfall": 0,
    "capacity_met": true
  }
}
```

## Related templates
- [[Templates/Stitch Two Project Color Deficit Rounding Worksheet|Stitch Two Project Color Deficit Rounding Worksheet]]
- [[Templates/Stitch Thread Lot Single Source Capacity Worksheet|Stitch Thread Lot Single Source Capacity Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
