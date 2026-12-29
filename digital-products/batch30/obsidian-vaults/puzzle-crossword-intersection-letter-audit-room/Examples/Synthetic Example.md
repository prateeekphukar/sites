# Synthetic Example

All example inputs original tiny invented records. No actual puzzle solve or uniqueness guarantee.

## Puzzle Crossword Intersection Letter Audit

### Adverse valid-shaped input
```json
{
  "puzzle_alias": "PUZ-A",
  "revision": "V1",
  "across": {
    "text": "CAT",
    "r": 2,
    "c": 1
  },
  "down": {
    "text": "ART",
    "r": 1,
    "c": 2
  }
}
```

### Expected review
CAT(2,1) crosses ART(1,2) at (2,2), offset1 each, A≠R; BAT yields A=A.

```json
{
  "status": "needs_information",
  "summary": "CAT(2,1) crosses ART(1,2) at (2,2), offset1 each, A≠R; BAT yields A=A.",
  "limitations": [
    "Original tiny supplied fictional inputs only; bounded check, not solving, generation, protected puzzle reproduction, uniqueness claim or actual game action."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "bounded_check_failure",
      "source_key": "scope",
      "evidence": "CAT(2,1) crosses ART(1,2) at (2,2), offset1 each, A≠R; BAT yields A=A.",
      "needed_clarification": "Resolve supplied recorded input inconsistency independently; do not invent puzzle content."
    }
  ],
  "crossing_exists": true,
  "across_offset": 1,
  "down_offset": 1,
  "across_letter": "A",
  "down_letter": "R",
  "match_count": 0,
  "held_count": 1
}
```

### Corrected positive input
```json
{
  "puzzle_alias": "PUZ-A",
  "revision": "V1",
  "across": {
    "text": "CAT",
    "r": 2,
    "c": 1
  },
  "down": {
    "text": "BAT",
    "r": 1,
    "c": 2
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
  "crossing_exists": true,
  "across_offset": 1,
  "down_offset": 1,
  "across_letter": "A",
  "down_letter": "A",
  "match_count": 1,
  "held_count": 0
}
```

## Puzzle Crossword Shared Start Number Audit

### Adverse valid-shaped input
```json
{
  "puzzle_alias": "PUZ-A",
  "revision": "V1",
  "entries": [
    {
      "id": "E1",
      "r": 1,
      "c": 1,
      "direction": "A",
      "recorded_number": 1
    },
    {
      "id": "E2",
      "r": 1,
      "c": 1,
      "direction": "D",
      "recorded_number": 2
    },
    {
      "id": "E3",
      "r": 2,
      "c": 1,
      "direction": "A",
      "recorded_number": 3
    }
  ]
}
```

### Expected review
Distinct starts 2; expected numbers1,1,2 vs recorded1,2,3 => one match and two mismatches.

```json
{
  "status": "needs_information",
  "summary": "Distinct starts 2; expected numbers1,1,2 vs recorded1,2,3 => one match and two mismatches.",
  "limitations": [
    "Original tiny supplied fictional inputs only; bounded check, not solving, generation, protected puzzle reproduction, uniqueness claim or actual game action."
  ],
  "needs_user_approval": false,
  "findings": [
    {
      "category": "bounded_check_failure",
      "source_key": "scope",
      "evidence": "Distinct starts 2; expected numbers1,1,2 vs recorded1,2,3 => one match and two mismatches.",
      "needed_clarification": "Resolve supplied recorded input inconsistency independently; do not invent puzzle content."
    }
  ],
  "distinct_starts": 2,
  "matched_count": 1,
  "held_count": 2,
  "results": [
    {
      "entry": "E1",
      "start": "1/1",
      "expected_number": 1,
      "recorded_number": 1,
      "state": "matched_recorded"
    },
    {
      "entry": "E2",
      "start": "1/1",
      "expected_number": 1,
      "recorded_number": 2,
      "state": "number_mismatch"
    },
    {
      "entry": "E3",
      "start": "2/1",
      "expected_number": 2,
      "recorded_number": 3,
      "state": "number_mismatch"
    }
  ]
}
```

### Corrected positive input
```json
{
  "puzzle_alias": "PUZ-A",
  "revision": "V1",
  "entries": [
    {
      "id": "E1",
      "r": 1,
      "c": 1,
      "direction": "A",
      "recorded_number": 1
    },
    {
      "id": "E2",
      "r": 1,
      "c": 1,
      "direction": "D",
      "recorded_number": 1
    },
    {
      "id": "E3",
      "r": 2,
      "c": 1,
      "direction": "A",
      "recorded_number": 2
    }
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
  "distinct_starts": 2,
  "matched_count": 3,
  "held_count": 0,
  "results": [
    {
      "entry": "E1",
      "start": "1/1",
      "expected_number": 1,
      "recorded_number": 1,
      "state": "matched_recorded"
    },
    {
      "entry": "E2",
      "start": "1/1",
      "expected_number": 1,
      "recorded_number": 1,
      "state": "matched_recorded"
    },
    {
      "entry": "E3",
      "start": "2/1",
      "expected_number": 2,
      "recorded_number": 2,
      "state": "matched_recorded"
    }
  ]
}
```

## Related templates
- [[Templates/Puzzle Crossword Intersection Letter Audit Worksheet|Puzzle Crossword Intersection Letter Audit Worksheet]]
- [[Templates/Puzzle Crossword Shared Start Number Audit Worksheet|Puzzle Crossword Shared Start Number Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
