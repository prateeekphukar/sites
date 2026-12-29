# Synthetic Example

All alias records and scores fictitious and recreational; not actual results, standings or decisions.

## Club Four Player Rotating Partner Audit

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
  "rounds": [
    {
      "round": "R1",
      "pair_one": [
        "A",
        "B"
      ],
      "pair_two": [
        "C",
        "D"
      ]
    },
    {
      "round": "R2",
      "pair_one": [
        "A",
        "C"
      ],
      "pair_two": [
        "B",
        "D"
      ]
    },
    {
      "round": "R3",
      "pair_one": [
        "A",
        "B"
      ],
      "pair_two": [
        "C",
        "D"
      ]
    }
  ]
}
```

### Expected review
Repeated AB/CD leaves AD/BC missing partners, AB/CD repeated; under-opponent AB/CD1 and over AD/BC3. Correct third AD/BC yields 1 partner and 2 opponent counts per pair.

```json
{
  "status": "needs_information",
  "summary": "Repeated AB/CD leaves AD/BC missing partners, AB/CD repeated; under-opponent AB/CD1 and over AD/BC3. Correct third AD/BC yields 1 partner and 2 opponent counts per pair.",
  "limitations": [
    "Fictional recreational synthetic aliases/records only; no actual scores, real rankings, wagering, official decisions, recommendations, schedules or actions."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "arithmetic_or_partition_mismatch",
      "source_key": "scope",
      "evidence": "Repeated AB/CD leaves AD/BC missing partners, AB/CD repeated; under-opponent AB/CD1 and over AD/BC3. Correct third AD/BC yields 1 partner and 2 opponent counts per pair.",
      "needed_clarification": "Resolve supplied fictional input only, no actual actions or decisions."
    }
  ],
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
  "partner_pair_counts": [
    {
      "pair": [
        "A",
        "B"
      ],
      "count": 2
    },
    {
      "pair": [
        "A",
        "C"
      ],
      "count": 1
    },
    {
      "pair": [
        "A",
        "D"
      ],
      "count": 0
    },
    {
      "pair": [
        "B",
        "C"
      ],
      "count": 0
    },
    {
      "pair": [
        "B",
        "D"
      ],
      "count": 1
    },
    {
      "pair": [
        "C",
        "D"
      ],
      "count": 2
    }
  ],
  "opponent_pair_counts": [
    {
      "pair": [
        "A",
        "B"
      ],
      "count": 1
    },
    {
      "pair": [
        "A",
        "C"
      ],
      "count": 2
    },
    {
      "pair": [
        "A",
        "D"
      ],
      "count": 3
    },
    {
      "pair": [
        "B",
        "C"
      ],
      "count": 3
    },
    {
      "pair": [
        "B",
        "D"
      ],
      "count": 2
    },
    {
      "pair": [
        "C",
        "D"
      ],
      "count": 1
    }
  ],
  "missing_partner_pairs": [
    [
      "A",
      "D"
    ],
    [
      "B",
      "C"
    ]
  ],
  "repeated_partner_pairs": [
    [
      "A",
      "B"
    ],
    [
      "C",
      "D"
    ]
  ],
  "missing_or_under_opponent_pairs": [
    [
      "A",
      "B"
    ],
    [
      "C",
      "D"
    ]
  ],
  "repeated_or_over_opponent_pairs": [
    [
      "A",
      "D"
    ],
    [
      "B",
      "C"
    ]
  ],
  "rotation_complete": false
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
    "rounds": [
      {
        "round": "R1",
        "pair_one": [
          "A",
          "B"
        ],
        "pair_two": [
          "C",
          "D"
        ]
      },
      {
        "round": "R2",
        "pair_one": [
          "A",
          "C"
        ],
        "pair_two": [
          "B",
          "D"
        ]
      },
      {
        "round": "R3",
        "pair_one": [
          "A",
          "D"
        ],
        "pair_two": [
          "B",
          "C"
        ]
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
    "partner_pair_counts": [
      {
        "pair": [
          "A",
          "B"
        ],
        "count": 1
      },
      {
        "pair": [
          "A",
          "C"
        ],
        "count": 1
      },
      {
        "pair": [
          "A",
          "D"
        ],
        "count": 1
      },
      {
        "pair": [
          "B",
          "C"
        ],
        "count": 1
      },
      {
        "pair": [
          "B",
          "D"
        ],
        "count": 1
      },
      {
        "pair": [
          "C",
          "D"
        ],
        "count": 1
      }
    ],
    "opponent_pair_counts": [
      {
        "pair": [
          "A",
          "B"
        ],
        "count": 2
      },
      {
        "pair": [
          "A",
          "C"
        ],
        "count": 2
      },
      {
        "pair": [
          "A",
          "D"
        ],
        "count": 2
      },
      {
        "pair": [
          "B",
          "C"
        ],
        "count": 2
      },
      {
        "pair": [
          "B",
          "D"
        ],
        "count": 2
      },
      {
        "pair": [
          "C",
          "D"
        ],
        "count": 2
      }
    ],
    "missing_partner_pairs": [],
    "repeated_partner_pairs": [],
    "missing_or_under_opponent_pairs": [],
    "repeated_or_over_opponent_pairs": [],
    "rotation_complete": true
  }
}
```

## Related templates
- [[Templates/Club Four Player Rotating Partner Audit Worksheet|Club Four Player Rotating Partner Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
