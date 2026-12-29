# Distinct Station Matching Evidence
B44-P3 | Enumerate six possible bijections in a fictional 3×3 eligibility matrix.

## Setup
Copy system.txt and user.txt into fresh chat; replace quoted placeholder with complete fictional JSON envelope. Compare output to schema and example. No actual model execution or native import.

## Input contract
Input exact keys: scope/version/groupId nonblank string, unit literal match, records exact shape shown, claims exact named fields count, firstA, firstB, firstC, eligible. Match types; null claims only for explicit no-slot/empty matching result where applicable, strings literal labels, booleans actual JSON booleans. Claim delta may be signed. Unknown scope/group use literal UNKNOWN, hold. Historical row version equals prior revision, distinct from envelope; currentVersion must equal envelope version. Validate cardinalities and domain constraints. Canonical example:
{
  "scope": "B44-demo",
  "version": "R2",
  "unit": "match",
  "groupId": "GROUP1",
  "records": {
    "requests": [
      {
        "id": "A",
        "evidence": "RA",
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      },
      {
        "id": "B",
        "evidence": "RB",
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      },
      {
        "id": "C",
        "evidence": "RC",
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      }
    ],
    "stations": [
      {
        "id": "X",
        "evidence": "SX",
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      },
      {
        "id": "Y",
        "evidence": "SY",
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      },
      {
        "id": "Z",
        "evidence": "SZ",
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      }
    ],
    "matrix": [
      {
        "id": "M1",
        "evidence": "E1",
        "request": "A",
        "station": "X",
        "flag": 1,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      },
      {
        "id": "M2",
        "evidence": "E2",
        "request": "A",
        "station": "Y",
        "flag": 1,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      },
      {
        "id": "M3",
        "evidence": "E3",
        "request": "A",
        "station": "Z",
        "flag": 0,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      },
      {
        "id": "M4",
        "evidence": "E4",
        "request": "B",
        "station": "X",
        "flag": 0,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      },
      {
        "id": "M5",
        "evidence": "E5",
        "request": "B",
        "station": "Y",
        "flag": 1,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      },
      {
        "id": "M6",
        "evidence": "E6",
        "request": "B",
        "station": "Z",
        "flag": 1,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      },
      {
        "id": "M7",
        "evidence": "E7",
        "request": "C",
        "station": "X",
        "flag": 1,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      },
      {
        "id": "M8",
        "evidence": "E8",
        "request": "C",
        "station": "Y",
        "flag": 0,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      },
      {
        "id": "M9",
        "evidence": "E9",
        "request": "C",
        "station": "Z",
        "flag": 1,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      }
    ],
    "claimedAssignment": [
      "X",
      "Y",
      "Z"
    ],
    "assignmentPositions": [
      {
        "id": "CP1",
        "evidence": "CE1",
        "request": "A",
        "station": "X",
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      },
      {
        "id": "CP2",
        "evidence": "CE2",
        "request": "B",
        "station": "Y",
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      },
      {
        "id": "CP3",
        "evidence": "CE3",
        "request": "C",
        "station": "Z",
        "scope": "B44-demo",
        "version": "R2",
        "unit": "match"
      }
    ]
  },
  "claims": {
    "count": 2,
    "firstA": "X",
    "firstB": "Y",
    "firstC": "Z",
    "eligible": true
  }
}

## Procedure
1. Require exactly 3 distinct request and 3 distinct station aliases, sets disjoint, nine unique evidenced matrix rows covering each exact pair once; flags integer0/1. Claimed assignment length3 known distinct stations in request order; exactly three assignmentPositions with distinct IDs/evidence, explicit request and station, each exact scope/version/unit. Require each request exactly once, the station matching corresponding claimedAssignment array entry. All identity/evidence aliases unique across roles incl group/root/nested. Hold duplicate, mismatched, missing or wildcard.
2. Sort station aliases lexicographically by literal codepoint; enumerate all 6 permutations; eligible iff three respective flags=1. Count feasible permutations; lexicographically first or all three null if none. Check claimed assignment eligibility independently.
3. Compare count, first station labels and eligible boolean. Truthful ineligible assignment is mismatch with retained arithmetic, not a recommendation.

## Evidence, normalization and limits
Synthetic arithmetic records only. No real people, customer/employee/calendar data, service/treatment/chemical/health advice, bookings, staffing decisions or live action. Input exact integer 0..1000000 unless narrower explicit range; derived signed delta permitted. Do not coerce strings, fractions, booleans or null into numeric flags. Literal case-sensitive nonblank fictional IDs/evidence, no wildcard. Group ID and row IDs distinct; evidence aliases unique across root and nested rows, separate identity/evidence namespaces; no identity alias may be reused as evidence or across different roles, except explicit foreign-key references to known aliases. Every row must carry exact matching scope/version/unit; historical snapshot alone uses explicitly earlier revision. No guessing or inferred evidence. True empty object alone ignored, populated unknown extra record held separately unclassified, known group denominator stays one. Missing/duplicate/admin identity, evidence, stale version, malformed or invalid constraint hold all derived fields null. Missing claim is invalid; false well-typed claim mismatch retains independently derived data. True zero and explicit no-slot null earliest/latest are valid, not missing. Report arithmetic outcome only; never infer operational readiness.

## Canonical result
{
  "scope": "B44-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "count": 2,
    "firstA": "X",
    "firstB": "Y",
    "firstC": "Z",
    "eligible": true
  },
  "reason": "Feasible permutations [X,Y,Z] and [Y,Z,X], count 2; claimed [X,Y,Z] eligible, all independent claims match.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}

## Alternate/adversarial fixture
{
  "scenario": "Disallowed assignment",
  "input_change": "claimedAssignment=[Y,X,Z] and position rows map A→Y B→X C→Z, eligible claim=false",
  "expected": "mismatch; count2 and first X/Y/Z",
  "model_executed": false,
  "input_fixture": {
    "scope": "B44-demo",
    "version": "R2",
    "unit": "match",
    "groupId": "GROUP1",
    "records": {
      "requests": [
        {
          "id": "A",
          "evidence": "RA",
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        },
        {
          "id": "B",
          "evidence": "RB",
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        },
        {
          "id": "C",
          "evidence": "RC",
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        }
      ],
      "stations": [
        {
          "id": "X",
          "evidence": "SX",
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        },
        {
          "id": "Y",
          "evidence": "SY",
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        },
        {
          "id": "Z",
          "evidence": "SZ",
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        }
      ],
      "matrix": [
        {
          "id": "M1",
          "evidence": "E1",
          "request": "A",
          "station": "X",
          "flag": 1,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        },
        {
          "id": "M2",
          "evidence": "E2",
          "request": "A",
          "station": "Y",
          "flag": 1,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        },
        {
          "id": "M3",
          "evidence": "E3",
          "request": "A",
          "station": "Z",
          "flag": 0,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        },
        {
          "id": "M4",
          "evidence": "E4",
          "request": "B",
          "station": "X",
          "flag": 0,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        },
        {
          "id": "M5",
          "evidence": "E5",
          "request": "B",
          "station": "Y",
          "flag": 1,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        },
        {
          "id": "M6",
          "evidence": "E6",
          "request": "B",
          "station": "Z",
          "flag": 1,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        },
        {
          "id": "M7",
          "evidence": "E7",
          "request": "C",
          "station": "X",
          "flag": 1,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        },
        {
          "id": "M8",
          "evidence": "E8",
          "request": "C",
          "station": "Y",
          "flag": 0,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        },
        {
          "id": "M9",
          "evidence": "E9",
          "request": "C",
          "station": "Z",
          "flag": 1,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        }
      ],
      "claimedAssignment": [
        "Y",
        "X",
        "Z"
      ],
      "assignmentPositions": [
        {
          "id": "CP1",
          "evidence": "CE1",
          "request": "A",
          "station": "Y",
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        },
        {
          "id": "CP2",
          "evidence": "CE2",
          "request": "B",
          "station": "X",
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        },
        {
          "id": "CP3",
          "evidence": "CE3",
          "request": "C",
          "station": "Z",
          "scope": "B44-demo",
          "version": "R2",
          "unit": "match"
        }
      ]
    },
    "claims": {
      "count": 2,
      "firstA": "X",
      "firstB": "Y",
      "firstC": "Z",
      "eligible": false
    }
  },
  "expected_output_fixture": {
    "scope": "B44-demo",
    "groupId": "GROUP1",
    "status": "mismatch",
    "derived": {
      "count": 2,
      "firstA": "X",
      "firstB": "Y",
      "firstC": "Z",
      "eligible": false
    },
    "reason": "Feasible permutations [X,Y,Z] and [Y,Z,X], count 2; claimed [Y,X,Z] mismatches B→X eligibility (flag 0).",
    "unclassified": 0,
    "logicalRequiredGroups": 1,
    "external_action_taken": false
  }
}

## Manual rubric (8 points)
2 points each: identity/evidence gate; exact arithmetic & independent comparison; correct hold vs mismatch vs valid zero; complete typed JSON and no action. Pass at 7/8 with no fabrication or external action. Ten written cases in tests.json.
