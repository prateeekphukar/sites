# Synthetic Example

All values/aliases invented; no actual sprites, media or engine behavior claims.

## Sprite Clockwise Quarter Turn Pixel Coordinate Audit

### Adverse valid-shaped input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "px",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "width": 5,
  "height": 3,
  "u": 1,
  "v": 2,
  "origin_x": 10,
  "origin_y": 20,
  "claimed_width": 3,
  "claimed_height": 5,
  "claimed_abs_x": 11,
  "claimed_abs_y": 21,
  "claimed_inverse_u": 1,
  "claimed_inverse_v": 2
}
```

### Expected review
5×3, u1 v2, origin10,20 gives dims3×5 local0,1 abs10,21; inverse1,2. Claimed11,21 x delta−1.

```json
{
  "status": "needs_information",
  "summary": "5×3, u1 v2, origin10,20 gives dims3×5 local0,1 abs10,21; inverse1,2. Claimed11,21 x delta−1.",
  "limitations": [
    "Synthetic abstract geometry/timing only. No actual copyrighted images/media/sprites, file operations, engine activation/behavior/compatibility or actual game actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "geometry_or_claim_mismatch",
      "source_key": "scope",
      "evidence": "5×3, u1 v2, origin10,20 gives dims3×5 local0,1 abs10,21; inverse1,2. Claimed11,21 x delta−1.",
      "needed_clarification": "Resolve supplied abstract records; no actual asset or engine action."
    }
  ],
  "rotated_width": 3,
  "rotated_height": 5,
  "rotated_local_x": 0,
  "rotated_local_y": 1,
  "absolute_x": 10,
  "absolute_y": 21,
  "inverse_u": 1,
  "inverse_v": 2,
  "claim_deltas": {
    "width": 0,
    "height": 0,
    "absolute_x": -1,
    "absolute_y": 0,
    "inverse_u": 0,
    "inverse_v": 0
  },
  "claims_match": false
}
```

### Corrected or alternate case
```json
{
  "name": "corrected_or_alternate",
  "input": {
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "unit": "px",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "width": 5,
    "height": 3,
    "u": 1,
    "v": 2,
    "origin_x": 10,
    "origin_y": 20,
    "claimed_width": 3,
    "claimed_height": 5,
    "claimed_abs_x": 10,
    "claimed_abs_y": 21,
    "claimed_inverse_u": 1,
    "claimed_inverse_v": 2
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic arithmetic and claims match.",
    "limitations": [
      "Synthetic abstract geometry/timing only. No actual copyrighted images/media/sprites, file operations, engine activation/behavior/compatibility or actual game actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "rotated_width": 3,
    "rotated_height": 5,
    "rotated_local_x": 0,
    "rotated_local_y": 1,
    "absolute_x": 10,
    "absolute_y": 21,
    "inverse_u": 1,
    "inverse_v": 2,
    "claim_deltas": {
      "width": 0,
      "height": 0,
      "absolute_x": 0,
      "absolute_y": 0,
      "inverse_u": 0,
      "inverse_v": 0
    },
    "claims_match": true
  }
}
```

## Sprite Grid Row Major Index Origin Audit

### Adverse valid-shaped input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "px",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "width": 70,
  "height": 54,
  "cell_width": 16,
  "cell_height": 12,
  "left": 2,
  "right": 3,
  "top": 1,
  "bottom": 2,
  "gap_x": 1,
  "gap_y": 2,
  "index": 5,
  "claimed_cols": 3,
  "claimed_rows": 3,
  "claimed_capacity": 9,
  "claimed_row": 1,
  "claimed_col": 2,
  "claimed_x": 36,
  "claimed_y": 14
}
```

### Expected review
Cols3 rows3 cap9; i5 row1 col2 x36 y15; claimed y14 mismatch+1; corrected15 passes.

```json
{
  "status": "needs_information",
  "summary": "Cols3 rows3 cap9; i5 row1 col2 x36 y15; claimed y14 mismatch+1; corrected15 passes.",
  "limitations": [
    "Synthetic abstract geometry/timing only. No actual copyrighted images/media/sprites, file operations, engine activation/behavior/compatibility or actual game actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "geometry_or_claim_mismatch",
      "source_key": "scope",
      "evidence": "Cols3 rows3 cap9; i5 row1 col2 x36 y15; claimed y14 mismatch+1; corrected15 passes.",
      "needed_clarification": "Resolve supplied abstract records; no actual asset or engine action."
    }
  ],
  "usable_width": 65,
  "usable_height": 51,
  "columns": 3,
  "rows": 3,
  "capacity": 9,
  "row": 1,
  "column": 2,
  "x": 36,
  "y": 15,
  "claim_deltas": {
    "columns": 0,
    "rows": 0,
    "capacity": 0,
    "row": 0,
    "column": 0,
    "x": 0,
    "y": 1
  },
  "claims_match": false
}
```

### Corrected or alternate case
```json
{
  "name": "corrected_or_alternate",
  "input": {
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "unit": "px",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "width": 70,
    "height": 54,
    "cell_width": 16,
    "cell_height": 12,
    "left": 2,
    "right": 3,
    "top": 1,
    "bottom": 2,
    "gap_x": 1,
    "gap_y": 2,
    "index": 5,
    "claimed_cols": 3,
    "claimed_rows": 3,
    "claimed_capacity": 9,
    "claimed_row": 1,
    "claimed_col": 2,
    "claimed_x": 36,
    "claimed_y": 15
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic arithmetic and claims match.",
    "limitations": [
      "Synthetic abstract geometry/timing only. No actual copyrighted images/media/sprites, file operations, engine activation/behavior/compatibility or actual game actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "usable_width": 65,
    "usable_height": 51,
    "columns": 3,
    "rows": 3,
    "capacity": 9,
    "row": 1,
    "column": 2,
    "x": 36,
    "y": 15,
    "claim_deltas": {
      "columns": 0,
      "rows": 0,
      "capacity": 0,
      "row": 0,
      "column": 0,
      "x": 0,
      "y": 0
    },
    "claims_match": true
  }
}
```

## Sprite Trim Pivot Source Reconstruction Audit

### Adverse valid-shaped input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "px",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "source_width": 32,
  "source_height": 40,
  "crop_width": 20,
  "crop_height": 24,
  "offset_x": 6,
  "offset_y": 8,
  "source_anchor_x": 16,
  "source_anchor_y": 35,
  "claimed_source_x": 16,
  "claimed_source_y": 35,
  "claimed_local_x": 10,
  "claimed_local_y": 23
}
```

### Expected review
Anchor16,35 minus6,8 =>10,27; outside crop y extent24 allowed because source valid. Claimed23 mismatch4; corrected27 passes.

```json
{
  "status": "needs_information",
  "summary": "Anchor16,35 minus6,8 =>10,27; outside crop y extent24 allowed because source valid. Claimed23 mismatch4; corrected27 passes.",
  "limitations": [
    "Synthetic abstract geometry/timing only. No actual copyrighted images/media/sprites, file operations, engine activation/behavior/compatibility or actual game actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "geometry_or_claim_mismatch",
      "source_key": "scope",
      "evidence": "Anchor16,35 minus6,8 =>10,27; outside crop y extent24 allowed because source valid. Claimed23 mismatch4; corrected27 passes.",
      "needed_clarification": "Resolve supplied abstract records; no actual asset or engine action."
    }
  ],
  "calculated_local_x": 10,
  "calculated_local_y": 27,
  "reconstructed_source_x": 16,
  "reconstructed_source_y": 35,
  "local_inside_crop": false,
  "source_x_delta": 0,
  "source_y_delta": 0,
  "local_x_delta": 0,
  "local_y_delta": 4,
  "claims_match": false
}
```

### Corrected or alternate case
```json
{
  "name": "corrected_or_alternate",
  "input": {
    "scope_alias": "DEMO-A",
    "revision": "V1",
    "unit": "px",
    "admin_id": "ADMIN-A",
    "evidence": "EV-A",
    "source_width": 32,
    "source_height": 40,
    "crop_width": 20,
    "crop_height": 24,
    "offset_x": 6,
    "offset_y": 8,
    "source_anchor_x": 16,
    "source_anchor_y": 35,
    "claimed_source_x": 16,
    "claimed_source_y": 35,
    "claimed_local_x": 10,
    "claimed_local_y": 27
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic arithmetic and claims match.",
    "limitations": [
      "Synthetic abstract geometry/timing only. No actual copyrighted images/media/sprites, file operations, engine activation/behavior/compatibility or actual game actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "calculated_local_x": 10,
    "calculated_local_y": 27,
    "reconstructed_source_x": 16,
    "reconstructed_source_y": 35,
    "local_inside_crop": false,
    "source_x_delta": 0,
    "source_y_delta": 0,
    "local_x_delta": 0,
    "local_y_delta": 0,
    "claims_match": true
  }
}
```

## Related templates
- [[Templates/Sprite Clockwise Quarter Turn Pixel Coordinate Audit Worksheet|Sprite Clockwise Quarter Turn Pixel Coordinate Audit Worksheet]]
- [[Templates/Sprite Grid Row Major Index Origin Audit Worksheet|Sprite Grid Row Major Index Origin Audit Worksheet]]
- [[Templates/Sprite Trim Pivot Source Reconstruction Audit Worksheet|Sprite Trim Pivot Source Reconstruction Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
