# Synthetic Example

All example inputs original tiny invented records. No actual puzzle solve or uniqueness guarantee.

## Puzzle Mini Sudoku Key Consistency Audit

### Adverse valid-shaped input
```json
{
  "puzzle_alias": "PUZ-A",
  "revision": "V1",
  "clues": [
    [
      1,
      0,
      0,
      4
    ],
    [
      0,
      4,
      1,
      0
    ],
    [
      0,
      1,
      0,
      3
    ],
    [
      4,
      0,
      0,
      1
    ]
  ],
  "solution": [
    [
      1,
      2,
      3,
      4
    ],
    [
      2,
      3,
      4,
      1
    ],
    [
      3,
      4,
      1,
      2
    ],
    [
      4,
      1,
      2,
      3
    ]
  ]
}
```

### Expected review
Latin rows/cols valid4 each; all four boxes invalid. Compatible clues selected from valid key 1234/3412/2143/4321; 8 clues, 3 match Latin, 5 mismatch at (2,2),(2,3),(3,2),(3,4),(4,4). Replacement key passes compatible clues.

```json
{
  "status": "needs_information",
  "summary": "Latin rows/cols valid4 each; all four boxes invalid. Compatible clues selected from valid key 1234/3412/2143/4321; 8 clues, 3 match Latin, 5 mismatch at (2,2),(2,3),(3,2),(3,4),(4,4). Replacement key passes compatible clues.",
  "limitations": [
    "Original tiny supplied fictional inputs only; bounded check, not solving, generation, protected puzzle reproduction, uniqueness claim or actual game action."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "bounded_check_failure",
      "source_key": "scope",
      "evidence": "Latin rows/cols valid4 each; all four boxes invalid. Compatible clues selected from valid key 1234/3412/2143/4321; 8 clues, 3 match Latin, 5 mismatch at (2,2),(2,3),(3,2),(3,4),(4,4). Replacement key passes compatible clues.",
      "needed_clarification": "Resolve supplied recorded input inconsistency independently; do not invent puzzle content."
    }
  ],
  "row_valid_count": 4,
  "column_valid_count": 4,
  "box_valid_count": 0,
  "clue_count": 8,
  "matching_clue_count": 3,
  "invalid_rows": [],
  "invalid_columns": [],
  "invalid_boxes": [
    1,
    2,
    3,
    4
  ],
  "clue_mismatches": [
    {
      "r": 2,
      "c": 2
    },
    {
      "r": 2,
      "c": 3
    },
    {
      "r": 3,
      "c": 2
    },
    {
      "r": 3,
      "c": 4
    },
    {
      "r": 4,
      "c": 4
    }
  ],
  "held_count": 1
}
```

### Corrected positive input
```json
{
  "puzzle_alias": "PUZ-A",
  "revision": "V1",
  "clues": [
    [
      1,
      0,
      0,
      4
    ],
    [
      0,
      4,
      1,
      0
    ],
    [
      0,
      1,
      0,
      3
    ],
    [
      4,
      0,
      0,
      1
    ]
  ],
  "solution": [
    [
      1,
      2,
      3,
      4
    ],
    [
      3,
      4,
      1,
      2
    ],
    [
      2,
      1,
      4,
      3
    ],
    [
      4,
      3,
      2,
      1
    ]
  ]
}
```

### Expected positive review
```json
{
  "status": "ready",
  "summary": "Corrected original input passes the bounded check.",
  "limitations": [
    "Original tiny supplied fictional inputs only; bounded check, not solving, generation, protected puzzle reproduction, uniqueness claim or actual game action."
  ],
  "needs_user_approval": false,
  "findings": [],
  "row_valid_count": 4,
  "column_valid_count": 4,
  "box_valid_count": 4,
  "clue_count": 8,
  "matching_clue_count": 8,
  "invalid_rows": [],
  "invalid_columns": [],
  "invalid_boxes": [],
  "clue_mismatches": [],
  "held_count": 0
}
```

## Related templates
- [[Templates/Puzzle Mini Sudoku Key Consistency Audit Worksheet|Puzzle Mini Sudoku Key Consistency Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
