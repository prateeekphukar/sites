# Synthetic Example

All example inputs original tiny invented records. No actual puzzle solve or uniqueness guarantee.

## Puzzle Wordsearch Exact Occurrence Audit

### Adverse valid-shaped input
```json
{
  "puzzle_alias": "PUZ-A",
  "revision": "V1",
  "grid": [
    "CATX",
    "XXXX",
    "CATX",
    "XXXX"
  ],
  "target": "CAT",
  "claim": {
    "r": 1,
    "c": 1,
    "direction": "E"
  }
}
```

### Expected review
48 directed paths; CAT at row1 col1 E and row3 col1 E; two occurrences; claim present but held.

```json
{
  "status": "needs_information",
  "summary": "48 directed paths; CAT at row1 col1 E and row3 col1 E; two occurrences; claim present but held.",
  "limitations": [
    "Original tiny supplied fictional inputs only; bounded check, not solving, generation, protected puzzle reproduction, uniqueness claim or actual game action."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "bounded_check_failure",
      "source_key": "scope",
      "evidence": "48 directed paths; CAT at row1 col1 E and row3 col1 E; two occurrences; claim present but held.",
      "needed_clarification": "Resolve supplied recorded input inconsistency independently; do not invent puzzle content."
    }
  ],
  "directed_paths_examined": 48,
  "occurrence_count": 2,
  "claimed_key_matches": true,
  "held_count": 1,
  "matches": [
    {
      "r": 1,
      "c": 1,
      "direction": "E"
    },
    {
      "r": 3,
      "c": 1,
      "direction": "E"
    }
  ]
}
```

### Corrected positive input
```json
{
  "puzzle_alias": "PUZ-A",
  "revision": "V1",
  "grid": [
    "CATX",
    "XXXX",
    "XXXX",
    "XXXX"
  ],
  "target": "CAT",
  "claim": {
    "r": 1,
    "c": 1,
    "direction": "E"
  }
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
  "directed_paths_examined": 48,
  "occurrence_count": 1,
  "claimed_key_matches": true,
  "held_count": 0,
  "matches": [
    {
      "r": 1,
      "c": 1,
      "direction": "E"
    }
  ]
}
```

## Puzzle Scramble Letter Multiplicity Audit

### Adverse valid-shaped input
```json
{
  "puzzle_alias": "PUZ-A",
  "revision": "V1",
  "source": "AABC",
  "candidate": "ABBC"
}
```

### Expected review
AABC histogram A2 B1 C1, ABBC A1 B2 C1; same set but mismatched counts A,B. BACA passes changed order and exact counts.

```json
{
  "status": "needs_information",
  "summary": "AABC histogram A2 B1 C1, ABBC A1 B2 C1; same set but mismatched counts A,B. BACA passes changed order and exact counts.",
  "limitations": [
    "Original tiny supplied fictional inputs only; bounded check, not solving, generation, protected puzzle reproduction, uniqueness claim or actual game action."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "bounded_check_failure",
      "source_key": "scope",
      "evidence": "AABC histogram A2 B1 C1, ABBC A1 B2 C1; same set but mismatched counts A,B. BACA passes changed order and exact counts.",
      "needed_clarification": "Resolve supplied recorded input inconsistency independently; do not invent puzzle content."
    }
  ],
  "source_histogram": [
    2,
    1,
    1,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0
  ],
  "candidate_histogram": [
    1,
    2,
    1,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0
  ],
  "mismatch_letters": [
    "A",
    "B"
  ],
  "different_order": true,
  "length_matches": true,
  "multiset_matches": false,
  "held_count": 1
}
```

### Corrected positive input
```json
{
  "puzzle_alias": "PUZ-A",
  "revision": "V1",
  "source": "AABC",
  "candidate": "BACA"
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
  "source_histogram": [
    2,
    1,
    1,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0
  ],
  "candidate_histogram": [
    2,
    1,
    1,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0
  ],
  "mismatch_letters": [],
  "different_order": true,
  "length_matches": true,
  "multiset_matches": true,
  "held_count": 0
}
```

## Puzzle Bingo Pair Overlap Budget

### Adverse valid-shaped input
```json
{
  "puzzle_alias": "PUZ-A",
  "revision": "V1",
  "educational_only": true,
  "card_a": [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F",
    "G",
    "H"
  ],
  "card_b": [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F",
    "I",
    "J"
  ],
  "overlap_cap": 5
}
```

### Expected review
Shared A–F=6; exclusives2+2; cap5 excess1 held, cap6 passes.

```json
{
  "status": "needs_information",
  "summary": "Shared A–F=6; exclusives2+2; cap5 excess1 held, cap6 passes.",
  "limitations": [
    "Original tiny supplied fictional inputs only; bounded check, not solving, generation, protected puzzle reproduction, uniqueness claim or actual game action."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "bounded_check_failure",
      "source_key": "scope",
      "evidence": "Shared A–F=6; exclusives2+2; cap5 excess1 held, cap6 passes.",
      "needed_clarification": "Resolve supplied recorded input inconsistency independently; do not invent puzzle content."
    }
  ],
  "overlap_count": 6,
  "overlap_tokens": [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F"
  ],
  "exclusive_a_count": 2,
  "exclusive_b_count": 2,
  "excess_over_cap": 1,
  "held_count": 1
}
```

### Corrected positive input
```json
{
  "puzzle_alias": "PUZ-A",
  "revision": "V1",
  "educational_only": true,
  "card_a": [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F",
    "G",
    "H"
  ],
  "card_b": [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F",
    "I",
    "J"
  ],
  "overlap_cap": 6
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
  "overlap_count": 6,
  "overlap_tokens": [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F"
  ],
  "exclusive_a_count": 2,
  "exclusive_b_count": 2,
  "excess_over_cap": 0,
  "held_count": 0
}
```

## Related templates
- [[Templates/Puzzle Wordsearch Exact Occurrence Audit Worksheet|Puzzle Wordsearch Exact Occurrence Audit Worksheet]]
- [[Templates/Puzzle Scramble Letter Multiplicity Audit Worksheet|Puzzle Scramble Letter Multiplicity Audit Worksheet]]
- [[Templates/Puzzle Bingo Pair Overlap Budget Worksheet|Puzzle Bingo Pair Overlap Budget Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
