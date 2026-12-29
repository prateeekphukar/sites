# Synthetic Example

All values invented and bounded. No actual chart, material or buying/cutting claims.

## Stitch Fabric Count Asymmetric Margin Fit

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "width_stitches": 100,
  "height_stitches": 60,
  "threads_per_inch": 28,
  "over_threads": 2,
  "left_mm": 20,
  "right_mm": 30,
  "top_mm": 10,
  "bottom_mm": 30,
  "piece_width_mm": 231,
  "piece_height_mm": 150
}
```

### Expected review
Required232×149; piece231×150 => width−1 height+1 held; piece232×150 arithmetic pass.

```json
{
  "status": "needs_information",
  "summary": "Required232×149; piece231×150 => width−1 height+1 held; piece232×150 arithmetic pass.",
  "limitations": [
    "Synthetic supplied arithmetic only. No actual chart, pattern, protected brands, advice on selection, cutting, purchase, material suitability or real action."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_condition_unmet",
      "source_key": "scope",
      "evidence": "Required232×149; piece231×150 => width−1 height+1 held; piece232×150 arithmetic pass.",
      "needed_clarification": "Review supplied fictional numbers; no actual cutting, shopping or selection action."
    }
  ],
  "base_width_mm": 182,
  "base_height_mm": 109,
  "required_width_mm": 232,
  "required_height_mm": 149,
  "width_surplus_mm": -1,
  "height_surplus_mm": 1,
  "width_fits": false,
  "height_fits": true,
  "fits": false
}
```

### Alternate input and output
```json
{
  "name": "alternate_positive",
  "input": {
    "scope_alias": "DEMO-A",
    "width_stitches": 100,
    "height_stitches": 60,
    "threads_per_inch": 28,
    "over_threads": 2,
    "left_mm": 20,
    "right_mm": 30,
    "top_mm": 10,
    "bottom_mm": 30,
    "piece_width_mm": 232,
    "piece_height_mm": 150
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic bounded arithmetic example.",
    "limitations": [
      "Synthetic supplied arithmetic only. No actual chart, pattern, protected brands, advice on selection, cutting, purchase, material suitability or real action."
    ],
    "needs_user_approval": false,
    "findings": [],
    "base_width_mm": 182,
    "base_height_mm": 109,
    "required_width_mm": 232,
    "required_height_mm": 149,
    "width_surplus_mm": 0,
    "height_surplus_mm": 1,
    "width_fits": true,
    "height_fits": true,
    "fits": true
  }
}
```

## Stitch Continuous Strand Remnant Bundle Capacity

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "remnants_mm": [
    40,
    40,
    40
  ],
  "continuous_length_mm": 60,
  "bundle_size": 2,
  "request_bundles": 1
}
```

### Expected review
40×3 total120 would pool1, but individual segment floors 0/0/0 =>0 bundles, shortfall1. 120+0+0 yields1.

```json
{
  "status": "needs_information",
  "summary": "40×3 total120 would pool1, but individual segment floors 0/0/0 =>0 bundles, shortfall1. 120+0+0 yields1.",
  "limitations": [
    "Synthetic supplied arithmetic only. No actual chart, pattern, protected brands, advice on selection, cutting, purchase, material suitability or real action."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_condition_unmet",
      "source_key": "scope",
      "evidence": "40×3 total120 would pool1, but individual segment floors 0/0/0 =>0 bundles, shortfall1. 120+0+0 yields1.",
      "needed_clarification": "Review supplied fictional numbers; no actual cutting, shopping or selection action."
    }
  ],
  "individual_segments": [
    0,
    0,
    0
  ],
  "segments_total": 0,
  "whole_bundles": 0,
  "pooled_bundles_diagnostic": 1,
  "pooled_leftover_mm": 0,
  "actual_leftover_mm": 120,
  "request_shortfall": 1,
  "request_met": false
}
```

### Alternate input and output
```json
{
  "name": "alternate_positive",
  "input": {
    "scope_alias": "DEMO-A",
    "remnants_mm": [
      120,
      0,
      0
    ],
    "continuous_length_mm": 60,
    "bundle_size": 2,
    "request_bundles": 1
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic bounded arithmetic example.",
    "limitations": [
      "Synthetic supplied arithmetic only. No actual chart, pattern, protected brands, advice on selection, cutting, purchase, material suitability or real action."
    ],
    "needs_user_approval": false,
    "findings": [],
    "individual_segments": [
      2,
      0,
      0
    ],
    "segments_total": 2,
    "whole_bundles": 1,
    "pooled_bundles_diagnostic": 1,
    "pooled_leftover_mm": 0,
    "actual_leftover_mm": 0,
    "request_shortfall": 0,
    "request_met": true
  }
}
```

## Related templates
- [[Templates/Stitch Fabric Count Asymmetric Margin Fit Worksheet|Stitch Fabric Count Asymmetric Margin Fit Worksheet]]
- [[Templates/Stitch Continuous Strand Remnant Bundle Capacity Worksheet|Stitch Continuous Strand Remnant Bundle Capacity Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
