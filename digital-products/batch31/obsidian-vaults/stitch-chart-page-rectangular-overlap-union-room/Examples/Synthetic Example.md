# Synthetic Example

All values invented and bounded. No actual chart, material or buying/cutting claims.

## Stitch Chart Page Rectangular Overlap Union

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "width": 10,
  "height": 4,
  "page_a": {
    "x1": 1,
    "x2": 6,
    "y1": 1,
    "y2": 4
  },
  "page_b": {
    "x1": 5,
    "x2": 10,
    "y1": 2,
    "y2": 4
  },
  "claimed_union": 40
}
```

### Expected review
Second y2..4 => areas24+18, overlap6, union36 gap4, claimed40 mismatch +4; full rectangle y1..4 yields40.

```json
{
  "status": "needs_information",
  "summary": "Second y2..4 => areas24+18, overlap6, union36 gap4, claimed40 mismatch +4; full rectangle y1..4 yields40.",
  "limitations": [
    "Synthetic supplied arithmetic only. No actual chart, pattern, protected brands, advice on selection, cutting, purchase, material suitability or real action."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_condition_unmet",
      "source_key": "scope",
      "evidence": "Second y2..4 => areas24+18, overlap6, union36 gap4, claimed40 mismatch +4; full rectangle y1..4 yields40.",
      "needed_clarification": "Review supplied fictional numbers; no actual cutting, shopping or selection action."
    }
  ],
  "area_a": 24,
  "area_b": 18,
  "intersection_area": 6,
  "union_area": 36,
  "uncovered_area": 4,
  "claimed_minus_calculated": 4,
  "claim_matches": false,
  "full_coverage": false
}
```

### Alternate input and output
```json
{
  "name": "alternate_positive",
  "input": {
    "scope_alias": "DEMO-A",
    "width": 10,
    "height": 4,
    "page_a": {
      "x1": 1,
      "x2": 6,
      "y1": 1,
      "y2": 4
    },
    "page_b": {
      "x1": 5,
      "x2": 10,
      "y1": 1,
      "y2": 4
    },
    "claimed_union": 40
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic bounded arithmetic example.",
    "limitations": [
      "Synthetic supplied arithmetic only. No actual chart, pattern, protected brands, advice on selection, cutting, purchase, material suitability or real action."
    ],
    "needs_user_approval": false,
    "findings": [],
    "area_a": 24,
    "area_b": 24,
    "intersection_area": 8,
    "union_area": 40,
    "uncovered_area": 0,
    "claimed_minus_calculated": 0,
    "claim_matches": true,
    "full_coverage": true
  }
}
```

## Stitch Chart Center Half Cell Parity

### Baseline input
```json
{
  "scope_alias": "DEMO-A",
  "width": 5,
  "height": 4,
  "claimed_x2": 4,
  "claimed_y2": 4
}
```

### Expected review
5×4 expected(5,4), x mid-cell y boundary. Claim(4,4) offset−1,0 held; (5,4) passes.

```json
{
  "status": "needs_information",
  "summary": "5×4 expected(5,4), x mid-cell y boundary. Claim(4,4) offset−1,0 held; (5,4) passes.",
  "limitations": [
    "Synthetic supplied arithmetic only. No actual chart, pattern, protected brands, advice on selection, cutting, purchase, material suitability or real action."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_condition_unmet",
      "source_key": "scope",
      "evidence": "5×4 expected(5,4), x mid-cell y boundary. Claim(4,4) offset−1,0 held; (5,4) passes.",
      "needed_clarification": "Review supplied fictional numbers; no actual cutting, shopping or selection action."
    }
  ],
  "expected_x2": 5,
  "expected_y2": 4,
  "x_offset2": -1,
  "y_offset2": 0,
  "x_center_type": "mid_cell",
  "y_center_type": "boundary",
  "x_matches": false,
  "y_matches": true,
  "center_matches": false
}
```

### Alternate input and output
```json
{
  "name": "alternate_positive",
  "input": {
    "scope_alias": "DEMO-A",
    "width": 5,
    "height": 4,
    "claimed_x2": 5,
    "claimed_y2": 4
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic bounded arithmetic example.",
    "limitations": [
      "Synthetic supplied arithmetic only. No actual chart, pattern, protected brands, advice on selection, cutting, purchase, material suitability or real action."
    ],
    "needs_user_approval": false,
    "findings": [],
    "expected_x2": 5,
    "expected_y2": 4,
    "x_offset2": 0,
    "y_offset2": 0,
    "x_center_type": "mid_cell",
    "y_center_type": "boundary",
    "x_matches": true,
    "y_matches": true,
    "center_matches": true
  }
}
```

## Related templates
- [[Templates/Stitch Chart Page Rectangular Overlap Union Worksheet|Stitch Chart Page Rectangular Overlap Union Worksheet]]
- [[Templates/Stitch Chart Center Half Cell Parity Worksheet|Stitch Chart Center Half Cell Parity Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
