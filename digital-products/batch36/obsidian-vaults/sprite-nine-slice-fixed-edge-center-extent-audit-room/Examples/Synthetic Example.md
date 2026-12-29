# Synthetic Example

All values/aliases invented; no actual sprites, media or engine behavior claims.

## Sprite Nine Slice Fixed Edge Center Extent Audit

### Adverse valid-shaped input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "px",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "source_width": 32,
  "source_height": 24,
  "target_width": 50,
  "target_height": 30,
  "left": 5,
  "right": 7,
  "top": 4,
  "bottom": 6,
  "claimed_source_center_width": 20,
  "claimed_source_center_height": 14,
  "claimed_target_center_width": 38,
  "claimed_target_center_height": 19
}
```

### Expected review
Source32×24 minus12/10 gives20×14. Target50×30 gives38×20; claimed19 height mismatch+1.

```json
{
  "status": "needs_information",
  "summary": "Source32×24 minus12/10 gives20×14. Target50×30 gives38×20; claimed19 height mismatch+1.",
  "limitations": [
    "Synthetic abstract geometry/timing only. No actual copyrighted images/media/sprites, file operations, engine activation/behavior/compatibility or actual game actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "geometry_or_claim_mismatch",
      "source_key": "scope",
      "evidence": "Source32×24 minus12/10 gives20×14. Target50×30 gives38×20; claimed19 height mismatch+1.",
      "needed_clarification": "Resolve supplied abstract records; no actual asset or engine action."
    }
  ],
  "source_center_width": 20,
  "source_center_height": 14,
  "target_center_width": 38,
  "target_center_height": 20,
  "target_collapsed_x": false,
  "target_collapsed_y": false,
  "claim_deltas": {
    "source_width": 0,
    "source_height": 0,
    "target_width": 0,
    "target_height": 1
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
    "source_width": 32,
    "source_height": 24,
    "target_width": 50,
    "target_height": 30,
    "left": 5,
    "right": 7,
    "top": 4,
    "bottom": 6,
    "claimed_source_center_width": 20,
    "claimed_source_center_height": 14,
    "claimed_target_center_width": 38,
    "claimed_target_center_height": 20
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic arithmetic and claims match.",
    "limitations": [
      "Synthetic abstract geometry/timing only. No actual copyrighted images/media/sprites, file operations, engine activation/behavior/compatibility or actual game actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "source_center_width": 20,
    "source_center_height": 14,
    "target_center_width": 38,
    "target_center_height": 20,
    "target_collapsed_x": false,
    "target_collapsed_y": false,
    "claim_deltas": {
      "source_width": 0,
      "source_height": 0,
      "target_width": 0,
      "target_height": 0
    },
    "claims_match": true
  }
}
```

## Sprite Padded Rectangle Disjoint Bounds Audit

### Adverse valid-shaped input
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "unit": "px",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "atlas_width": 64,
  "atlas_height": 32,
  "rectangles": [
    {
      "alias": "A",
      "x": 2,
      "y": 2,
      "width": 16,
      "height": 12,
      "padding": 2,
      "evidence": "RE-A",
      "claimed_left": 0,
      "claimed_top": 0,
      "claimed_right": 20,
      "claimed_bottom": 16,
      "claimed_area": 320
    },
    {
      "alias": "B",
      "x": 21,
      "y": 2,
      "width": 16,
      "height": 12,
      "padding": 2,
      "evidence": "RE-B",
      "claimed_left": 19,
      "claimed_top": 0,
      "claimed_right": 39,
      "claimed_bottom": 16,
      "claimed_area": 320
    }
  ],
  "claimed_overlap_area": 16
}
```

### Expected review
A envelope0..20 x0..16, B x21 envelope19..39, overlap1×16=16 held; B22 touch zero.

```json
{
  "status": "needs_information",
  "summary": "A envelope0..20 x0..16, B x21 envelope19..39, overlap1×16=16 held; B22 touch zero.",
  "limitations": [
    "Synthetic abstract geometry/timing only. No actual copyrighted images/media/sprites, file operations, engine activation/behavior/compatibility or actual game actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "geometry_or_claim_mismatch",
      "source_key": "scope",
      "evidence": "A envelope0..20 x0..16, B x21 envelope19..39, overlap1×16=16 held; B22 touch zero.",
      "needed_clarification": "Resolve supplied abstract records; no actual asset or engine action."
    }
  ],
  "envelopes": [
    {
      "alias": "A",
      "left": 0,
      "top": 0,
      "right": 20,
      "bottom": 16,
      "area": 320,
      "claims_match": true
    },
    {
      "alias": "B",
      "left": 19,
      "top": 0,
      "right": 39,
      "bottom": 16,
      "area": 320,
      "claims_match": true
    }
  ],
  "intersection_width": 1,
  "intersection_height": 16,
  "overlap_area": 16,
  "overlap_claim_delta": 0,
  "bounds_claims_match": true,
  "claims_match": true,
  "disjoint": false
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
    "atlas_width": 64,
    "atlas_height": 32,
    "rectangles": [
      {
        "alias": "A",
        "x": 2,
        "y": 2,
        "width": 16,
        "height": 12,
        "padding": 2,
        "evidence": "RE-A",
        "claimed_left": 0,
        "claimed_top": 0,
        "claimed_right": 20,
        "claimed_bottom": 16,
        "claimed_area": 320
      },
      {
        "alias": "B",
        "x": 22,
        "y": 2,
        "width": 16,
        "height": 12,
        "padding": 2,
        "evidence": "RE-B",
        "claimed_left": 20,
        "claimed_top": 0,
        "claimed_right": 40,
        "claimed_bottom": 16,
        "claimed_area": 320
      }
    ],
    "claimed_overlap_area": 0
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic arithmetic and claims match.",
    "limitations": [
      "Synthetic abstract geometry/timing only. No actual copyrighted images/media/sprites, file operations, engine activation/behavior/compatibility or actual game actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "envelopes": [
      {
        "alias": "A",
        "left": 0,
        "top": 0,
        "right": 20,
        "bottom": 16,
        "area": 320,
        "claims_match": true
      },
      {
        "alias": "B",
        "left": 20,
        "top": 0,
        "right": 40,
        "bottom": 16,
        "area": 320,
        "claims_match": true
      }
    ],
    "intersection_width": 0,
    "intersection_height": 16,
    "overlap_area": 0,
    "overlap_claim_delta": 0,
    "bounds_claims_match": true,
    "claims_match": true,
    "disjoint": true
  }
}
```

## Related templates
- [[Templates/Sprite Nine Slice Fixed Edge Center Extent Audit Worksheet|Sprite Nine Slice Fixed Edge Center Extent Audit Worksheet]]
- [[Templates/Sprite Padded Rectangle Disjoint Bounds Audit Worksheet|Sprite Padded Rectangle Disjoint Bounds Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
