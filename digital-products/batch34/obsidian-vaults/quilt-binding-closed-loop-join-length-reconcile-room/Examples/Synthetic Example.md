# Synthetic Example

All values fabricated. No actual chart, material, purchase or cutting claims.

## Quilt Binding Closed Loop Join Length Reconcile

### Baseline
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "unit": "mm",
  "width": 300,
  "height": 200,
  "strip_count": 5,
  "strip_length": 215,
  "overlap": 15,
  "claimed_closed_net": 1015,
  "claimed_perimeter": 1000
}
```

### Expected review
Closed 1075−75=1000; open1015 diagnostic; perimeter1000. Claim1015 held; corrected1000 passes.

```json
{
  "status": "needs_information",
  "summary": "Closed 1075−75=1000; open1015 diagnostic; perimeter1000. Claim1015 held; corrected1000 passes.",
  "limitations": [
    "Synthetic arithmetic only, no actual quilt patterns/art, cutting, material instructions, purchasing or suitability guarantee."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_condition_unmet",
      "source_key": "scope",
      "evidence": "Closed 1075−75=1000; open1015 diagnostic; perimeter1000. Claim1015 held; corrected1000 passes.",
      "needed_clarification": "Review supplied synthetic inputs, no actual material/cutting action."
    }
  ],
  "raw_strip_total": 1075,
  "closed_join_count": 5,
  "open_join_count": 4,
  "closed_net": 1000,
  "open_net_diagnostic": 1015,
  "perimeter": 1000,
  "closed_surplus": 0,
  "net_claim_delta": -15,
  "perimeter_claim_delta": 0,
  "claims_match": false,
  "capacity_meets": true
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
    "width": 300,
    "height": 200,
    "strip_count": 5,
    "strip_length": 215,
    "overlap": 15,
    "claimed_closed_net": 1000,
    "claimed_perimeter": 1000
  },
  "expected_output": {
    "status": "ready",
    "summary": "Alternate synthetic counterexample or corrected arithmetic; see exact sample values.",
    "limitations": [
      "Synthetic arithmetic only, no actual quilt patterns/art, cutting, material instructions, purchasing or suitability guarantee."
    ],
    "needs_user_approval": false,
    "findings": [],
    "raw_strip_total": 1075,
    "closed_join_count": 5,
    "open_join_count": 4,
    "closed_net": 1000,
    "open_net_diagnostic": 1015,
    "perimeter": 1000,
    "closed_surplus": 0,
    "net_claim_delta": 0,
    "perimeter_claim_delta": 0,
    "claims_match": true,
    "capacity_meets": true
  }
}
```

## Quilt Backing Panel Join Overlap Axis Audit

### Baseline
```json
{
  "scope_alias": "DEMO-A",
  "revision": "V1",
  "admin_id": "ADMIN-A",
  "evidence": "EV-A",
  "unit": "mm",
  "panels": [
    {
      "alias": "P1",
      "width": 500,
      "height": 900,
      "evidence": "PE1"
    },
    {
      "alias": "P2",
      "width": 400,
      "height": 920,
      "evidence": "PE2"
    },
    {
      "alias": "P3",
      "width": 300,
      "height": 910,
      "evidence": "PE3"
    }
  ],
  "overlap_1": 20,
  "overlap_2": 30,
  "claimed_width": 1150,
  "claimed_height": 900,
  "target_width": 1150,
  "target_height": 900
}
```

### Expected review
1200−50=1150, min height900. Claim1150×900 target same passes; claim920/target910 height fails.

```json
{
  "status": "ready",
  "summary": "1200−50=1150, min height900. Claim1150×900 target same passes; claim920/target910 height fails.",
  "limitations": [
    "Synthetic arithmetic only, no actual quilt patterns/art, cutting, material instructions, purchasing or suitability guarantee."
  ],
  "needs_user_approval": false,
  "findings": [],
  "raw_width": 1200,
  "total_overlap": 50,
  "net_width": 1150,
  "net_height": 900,
  "width_claim_delta": 0,
  "height_claim_delta": 0,
  "width_target_surplus": 0,
  "height_target_surplus": 0,
  "claims_match": true,
  "both_axes_meet": true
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
    "panels": [
      {
        "alias": "P1",
        "width": 500,
        "height": 900,
        "evidence": "PE1"
      },
      {
        "alias": "P2",
        "width": 400,
        "height": 920,
        "evidence": "PE2"
      },
      {
        "alias": "P3",
        "width": 300,
        "height": 910,
        "evidence": "PE3"
      }
    ],
    "overlap_1": 20,
    "overlap_2": 30,
    "claimed_width": 1150,
    "claimed_height": 920,
    "target_width": 1150,
    "target_height": 910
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
    "raw_width": 1200,
    "total_overlap": 50,
    "net_width": 1150,
    "net_height": 900,
    "width_claim_delta": 0,
    "height_claim_delta": -20,
    "width_target_surplus": 0,
    "height_target_surplus": -10,
    "claims_match": false,
    "both_axes_meet": false
  }
}
```

## Related templates
- [[Templates/Quilt Binding Closed Loop Join Length Reconcile Worksheet|Quilt Binding Closed Loop Join Length Reconcile Worksheet]]
- [[Templates/Quilt Backing Panel Join Overlap Axis Audit Worksheet|Quilt Backing Panel Join Overlap Axis Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
