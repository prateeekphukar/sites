# Synthetic Example

All alias records and scores fictitious and recreational; not actual results, standings or decisions.

## Club Semifinal Final Participant Provenance

### Adverse valid-shaped input
```json
{
  "scope_alias": "DEMO-A",
  "aliases": [
    "A",
    "B",
    "C",
    "D"
  ],
  "semifinal_1": {
    "home": "A",
    "away": "B",
    "home_score": 2,
    "away_score": 1,
    "completed": true
  },
  "semifinal_2": {
    "home": "C",
    "away": "D",
    "home_score": 0,
    "away_score": 3,
    "completed": true
  },
  "final_slot_1": "A",
  "final_slot_2": "C"
}
```

### Expected review
A wins semi1, D wins semi2; claimed A,C wrong slot2; corrected A,D passes synthetic provenance.

```json
{
  "status": "needs_information",
  "summary": "A wins semi1, D wins semi2; claimed A,C wrong slot2; corrected A,D passes synthetic provenance.",
  "limitations": [
    "Fictional recreational synthetic aliases/records only; no actual scores, real rankings, wagering, official decisions, recommendations, schedules or actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_or_partition_mismatch",
      "source_key": "scope",
      "evidence": "A wins semi1, D wins semi2; claimed A,C wrong slot2; corrected A,D passes synthetic provenance.",
      "needed_clarification": "Resolve supplied fictional input only, no actual actions or decisions."
    }
  ],
  "semifinal_1_winner": "A",
  "semifinal_2_winner": "D",
  "slot_1_match": true,
  "slot_2_match": false,
  "unresolved_count": 0,
  "provenance_matches": false
}
```

### Corrected positive example
```json
{
  "name": "corrected_positive",
  "input": {
    "scope_alias": "DEMO-A",
    "aliases": [
      "A",
      "B",
      "C",
      "D"
    ],
    "semifinal_1": {
      "home": "A",
      "away": "B",
      "home_score": 2,
      "away_score": 1,
      "completed": true
    },
    "semifinal_2": {
      "home": "C",
      "away": "D",
      "home_score": 0,
      "away_score": 3,
      "completed": true
    },
    "final_slot_1": "A",
    "final_slot_2": "D"
  },
  "expected_output": {
    "status": "ready",
    "summary": "Corrected fictional record matches the bounded arithmetic or partition check.",
    "limitations": [
      "Fictional recreational synthetic aliases/records only; no actual scores, real rankings, wagering, official decisions, recommendations, schedules or actions."
    ],
    "needs_user_approval": false,
    "findings": [],
    "semifinal_1_winner": "A",
    "semifinal_2_winner": "D",
    "slot_1_match": true,
    "slot_2_match": true,
    "unresolved_count": 0,
    "provenance_matches": true
  }
}
```

## Club Three Team Bye Round Partition Audit

### Adverse valid-shaped input
```json
{
  "scope_alias": "DEMO-A",
  "aliases": [
    "A",
    "B",
    "C"
  ],
  "rounds": [
    {
      "round": "R1",
      "played": [
        "A",
        "B"
      ],
      "bye": "B"
    },
    {
      "round": "R2",
      "played": [
        "A",
        "C"
      ],
      "bye": "B"
    },
    {
      "round": "R3",
      "played": [
        "B",
        "C"
      ],
      "bye": "A"
    }
  ]
}
```

### Expected review
AB bye B invalid, pair coverage still all once. B repeated bye, C missing. Correct R1 bye C passes.

```json
{
  "status": "needs_information",
  "summary": "AB bye B invalid, pair coverage still all once. B repeated bye, C missing. Correct R1 bye C passes.",
  "limitations": [
    "Fictional recreational synthetic aliases/records only; no actual scores, real rankings, wagering, official decisions, recommendations, schedules or actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_or_partition_mismatch",
      "source_key": "scope",
      "evidence": "AB bye B invalid, pair coverage still all once. B repeated bye, C missing. Correct R1 bye C passes.",
      "needed_clarification": "Resolve supplied fictional input only, no actual actions or decisions."
    }
  ],
  "round_results": [
    {
      "round": "R1",
      "partition_valid": false
    },
    {
      "round": "R2",
      "partition_valid": true
    },
    {
      "round": "R3",
      "partition_valid": true
    }
  ],
  "valid_partition_count": 2,
  "missing_played_pairs": [],
  "repeated_played_pairs": [],
  "missing_byes": [
    "C"
  ],
  "repeated_byes": [
    "B"
  ],
  "partition_complete": false
}
```

### Corrected positive example
```json
{
  "name": "corrected_positive",
  "input": {
    "scope_alias": "DEMO-A",
    "aliases": [
      "A",
      "B",
      "C"
    ],
    "rounds": [
      {
        "round": "R1",
        "played": [
          "A",
          "B"
        ],
        "bye": "C"
      },
      {
        "round": "R2",
        "played": [
          "A",
          "C"
        ],
        "bye": "B"
      },
      {
        "round": "R3",
        "played": [
          "B",
          "C"
        ],
        "bye": "A"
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
    "round_results": [
      {
        "round": "R1",
        "partition_valid": true
      },
      {
        "round": "R2",
        "partition_valid": true
      },
      {
        "round": "R3",
        "partition_valid": true
      }
    ],
    "valid_partition_count": 3,
    "missing_played_pairs": [],
    "repeated_played_pairs": [],
    "missing_byes": [],
    "repeated_byes": [],
    "partition_complete": true
  }
}
```

## Related templates
- [[Templates/Club Semifinal Final Participant Provenance Worksheet|Club Semifinal Final Participant Provenance Worksheet]]
- [[Templates/Club Three Team Bye Round Partition Audit Worksheet|Club Three Team Bye Round Partition Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
