# Synthetic Example

All alias records and scores fictitious and recreational; not actual results, standings or decisions.

## Club Tied Trio Mini Table Audit

### Adverse valid-shaped input
```json
{
  "scope_alias": "DEMO-A",
  "teams": [
    {
      "alias": "A",
      "overall_points": 8,
      "claimed_mini_points": 3,
      "claimed_diff": 3
    },
    {
      "alias": "B",
      "overall_points": 8,
      "claimed_mini_points": 3,
      "claimed_diff": 2
    },
    {
      "alias": "C",
      "overall_points": 8,
      "claimed_mini_points": 3,
      "claimed_diff": 1
    }
  ],
  "games": [
    {
      "home": "A",
      "away": "B",
      "home_score": 3,
      "away_score": 0,
      "completed": true
    },
    {
      "home": "B",
      "away": "C",
      "home_score": 2,
      "away_score": 0,
      "completed": true
    },
    {
      "home": "C",
      "away": "A",
      "home_score": 1,
      "away_score": 0,
      "completed": true
    }
  ],
  "synthetic_rule": "3/1/0"
}
```

### Expected review
All3 pts; for/against A3/1,B2/3,C1/2 => +2,−1,−1. Claimed raw for 3,2,1 all mismatch; corrected pass.

```json
{
  "status": "needs_information",
  "summary": "All3 pts; for/against A3/1,B2/3,C1/2 => +2,−1,−1. Claimed raw for 3,2,1 all mismatch; corrected pass.",
  "limitations": [
    "Fictional recreational synthetic aliases/records only; no actual scores, real rankings, wagering, official decisions, recommendations, schedules or actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_or_partition_mismatch",
      "source_key": "scope",
      "evidence": "All3 pts; for/against A3/1,B2/3,C1/2 => +2,−1,−1. Claimed raw for 3,2,1 all mismatch; corrected pass.",
      "needed_clarification": "Resolve supplied fictional input only, no actual actions or decisions."
    }
  ],
  "mini_table": [
    {
      "alias": "A",
      "mini_points": 3,
      "score_for": 3,
      "score_against": 1,
      "difference": 2,
      "claims_match": false
    },
    {
      "alias": "B",
      "mini_points": 3,
      "score_for": 2,
      "score_against": 3,
      "difference": -1,
      "claims_match": false
    },
    {
      "alias": "C",
      "mini_points": 3,
      "score_for": 1,
      "score_against": 2,
      "difference": -1,
      "claims_match": false
    }
  ],
  "matched_claim_count": 0,
  "claim_mismatch_count": 3
}
```

### Corrected positive example
```json
{
  "name": "corrected_positive",
  "input": {
    "scope_alias": "DEMO-A",
    "teams": [
      {
        "alias": "A",
        "overall_points": 8,
        "claimed_mini_points": 3,
        "claimed_diff": 2
      },
      {
        "alias": "B",
        "overall_points": 8,
        "claimed_mini_points": 3,
        "claimed_diff": -1
      },
      {
        "alias": "C",
        "overall_points": 8,
        "claimed_mini_points": 3,
        "claimed_diff": -1
      }
    ],
    "games": [
      {
        "home": "A",
        "away": "B",
        "home_score": 3,
        "away_score": 0,
        "completed": true
      },
      {
        "home": "B",
        "away": "C",
        "home_score": 2,
        "away_score": 0,
        "completed": true
      },
      {
        "home": "C",
        "away": "A",
        "home_score": 1,
        "away_score": 0,
        "completed": true
      }
    ],
    "synthetic_rule": "3/1/0"
  },
  "expected_output": {
    "status": "ready",
    "summary": "Corrected fictional record matches the bounded arithmetic or partition check.",
    "limitations": [
      "Fictional recreational synthetic aliases/records only; no actual scores, real rankings, wagering, official decisions, recommendations, schedules or actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "mini_table": [
      {
        "alias": "A",
        "mini_points": 3,
        "score_for": 3,
        "score_against": 1,
        "difference": 2,
        "claims_match": true
      },
      {
        "alias": "B",
        "mini_points": 3,
        "score_for": 2,
        "score_against": 3,
        "difference": -1,
        "claims_match": true
      },
      {
        "alias": "C",
        "mini_points": 3,
        "score_for": 1,
        "score_against": 2,
        "difference": -1,
        "claims_match": true
      }
    ],
    "matched_claim_count": 3,
    "claim_mismatch_count": 0
  }
}
```

## Club Two Leg Swapped Side Aggregate Audit

### Adverse valid-shaped input
```json
{
  "scope_alias": "DEMO-A",
  "participant_a": "A",
  "participant_b": "B",
  "legs": [
    {
      "home": "A",
      "away": "B",
      "home_score": 1,
      "away_score": 2,
      "completed": true
    },
    {
      "home": "B",
      "away": "A",
      "home_score": 0,
      "away_score": 3,
      "completed": true
    }
  ],
  "claimed_a_total": 1,
  "claimed_b_total": 5
}
```

### Expected review
A=1+3=4 B=2+0=2. Claimed raw home/away 1/5 wrong, +3/−3. Corrected4/2 pass.

```json
{
  "status": "needs_information",
  "summary": "A=1+3=4 B=2+0=2. Claimed raw home/away 1/5 wrong, +3/−3. Corrected4/2 pass.",
  "limitations": [
    "Fictional recreational synthetic aliases/records only; no actual scores, real rankings, wagering, official decisions, recommendations, schedules or actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_or_partition_mismatch",
      "source_key": "scope",
      "evidence": "A=1+3=4 B=2+0=2. Claimed raw home/away 1/5 wrong, +3/−3. Corrected4/2 pass.",
      "needed_clarification": "Resolve supplied fictional input only, no actual actions or decisions."
    }
  ],
  "a_total": 4,
  "b_total": 2,
  "a_claim_delta": 3,
  "b_claim_delta": -3,
  "claims_match": false,
  "aggregate_tied": false,
  "unresolved_tie": false
}
```

### Corrected positive example
```json
{
  "name": "corrected_positive",
  "input": {
    "scope_alias": "DEMO-A",
    "participant_a": "A",
    "participant_b": "B",
    "legs": [
      {
        "home": "A",
        "away": "B",
        "home_score": 1,
        "away_score": 2,
        "completed": true
      },
      {
        "home": "B",
        "away": "A",
        "home_score": 0,
        "away_score": 3,
        "completed": true
      }
    ],
    "claimed_a_total": 4,
    "claimed_b_total": 2
  },
  "expected_output": {
    "status": "ready",
    "summary": "Corrected fictional record matches the bounded arithmetic or partition check.",
    "limitations": [
      "Fictional recreational synthetic aliases/records only; no actual scores, real rankings, wagering, official decisions, recommendations, schedules or actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "a_total": 4,
    "b_total": 2,
    "a_claim_delta": 0,
    "b_claim_delta": 0,
    "claims_match": true,
    "aggregate_tied": false,
    "unresolved_tie": false
  }
}
```

## Club Shared Competition Rank Reconcile

### Adverse valid-shaped input
```json
{
  "scope_alias": "DEMO-A",
  "teams": [
    {
      "alias": "A",
      "points": 8,
      "score_for": 10,
      "score_against": 5,
      "claimed_rank": 1
    },
    {
      "alias": "B",
      "points": 8,
      "score_for": 10,
      "score_against": 5,
      "claimed_rank": 2
    },
    {
      "alias": "C",
      "points": 8,
      "score_for": 9,
      "score_against": 4,
      "claimed_rank": 3
    },
    {
      "alias": "D",
      "points": 7,
      "score_for": 15,
      "score_against": 1,
      "claimed_rank": 4
    }
  ]
}
```

### Expected review
A/B tied rank1, C rank3, D rank4. Claimed ordinal ranks1,2,3,4 fails B; shared corrected passes.

```json
{
  "status": "needs_information",
  "summary": "A/B tied rank1, C rank3, D rank4. Claimed ordinal ranks1,2,3,4 fails B; shared corrected passes.",
  "limitations": [
    "Fictional recreational synthetic aliases/records only; no actual scores, real rankings, wagering, official decisions, recommendations, schedules or actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_or_partition_mismatch",
      "source_key": "scope",
      "evidence": "A/B tied rank1, C rank3, D rank4. Claimed ordinal ranks1,2,3,4 fails B; shared corrected passes.",
      "needed_clarification": "Resolve supplied fictional input only, no actual actions or decisions."
    }
  ],
  "ranks": [
    {
      "alias": "A",
      "difference": 5,
      "calculated_rank": 1,
      "claimed_rank": 1,
      "claims_match": true
    },
    {
      "alias": "B",
      "difference": 5,
      "calculated_rank": 1,
      "claimed_rank": 2,
      "claims_match": false
    },
    {
      "alias": "C",
      "difference": 5,
      "calculated_rank": 3,
      "claimed_rank": 3,
      "claims_match": true
    },
    {
      "alias": "D",
      "difference": 14,
      "calculated_rank": 4,
      "claimed_rank": 4,
      "claims_match": true
    }
  ],
  "matched_claim_count": 3,
  "claim_mismatch_count": 1
}
```

### Corrected positive example
```json
{
  "name": "corrected_positive",
  "input": {
    "scope_alias": "DEMO-A",
    "teams": [
      {
        "alias": "A",
        "points": 8,
        "score_for": 10,
        "score_against": 5,
        "claimed_rank": 1
      },
      {
        "alias": "B",
        "points": 8,
        "score_for": 10,
        "score_against": 5,
        "claimed_rank": 1
      },
      {
        "alias": "C",
        "points": 8,
        "score_for": 9,
        "score_against": 4,
        "claimed_rank": 3
      },
      {
        "alias": "D",
        "points": 7,
        "score_for": 15,
        "score_against": 1,
        "claimed_rank": 4
      }
    ]
  },
  "expected_output": {
    "status": "ready",
    "summary": "Corrected fictional record matches the bounded arithmetic or partition check.",
    "limitations": [
      "Fictional recreational synthetic aliases/records only; no actual scores, real rankings, wagering, official decisions, recommendations, schedules or actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "ranks": [
      {
        "alias": "A",
        "difference": 5,
        "calculated_rank": 1,
        "claimed_rank": 1,
        "claims_match": true
      },
      {
        "alias": "B",
        "difference": 5,
        "calculated_rank": 1,
        "claimed_rank": 1,
        "claims_match": true
      },
      {
        "alias": "C",
        "difference": 5,
        "calculated_rank": 3,
        "claimed_rank": 3,
        "claims_match": true
      },
      {
        "alias": "D",
        "difference": 14,
        "calculated_rank": 4,
        "claimed_rank": 4,
        "claims_match": true
      }
    ],
    "matched_claim_count": 4,
    "claim_mismatch_count": 0
  }
}
```

## Related templates
- [[Templates/Club Tied Trio Mini Table Audit Worksheet|Club Tied Trio Mini Table Audit Worksheet]]
- [[Templates/Club Two Leg Swapped Side Aggregate Audit Worksheet|Club Two Leg Swapped Side Aggregate Audit Worksheet]]
- [[Templates/Club Shared Competition Rank Reconcile Worksheet|Club Shared Competition Rank Reconcile Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
