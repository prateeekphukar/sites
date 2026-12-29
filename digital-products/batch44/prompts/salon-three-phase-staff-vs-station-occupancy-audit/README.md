# Three Phase Occupancy Record
B44-P1 | Audit abstract phase and released gap arithmetic without scheduling.

## Setup
Copy system.txt and user.txt into fresh chat; replace quoted placeholder with complete fictional JSON envelope. Compare output to schema and example. No actual model execution or native import.

## Input contract
Input exact keys: scope/version/groupId nonblank string, unit literal minute, records exact shape shown, claims exact named fields gapStart, gapEnd, end, station, staff, released. Match types; null claims only for explicit no-slot/empty matching result where applicable, strings literal labels, booleans actual JSON booleans. Claim delta may be signed. Unknown scope/group use literal UNKNOWN, hold. Historical row version equals prior revision, distinct from envelope; currentVersion must equal envelope version. Validate cardinalities and domain constraints. Canonical example:
{
  "scope": "B44-demo",
  "version": "R2",
  "unit": "minute",
  "groupId": "GROUP1",
  "records": {
    "start": 10,
    "startEvidence": "S1",
    "phases": [
      {
        "id": "A",
        "evidence": "E1",
        "kind": "active",
        "duration": 15,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "minute"
      },
      {
        "id": "G",
        "evidence": "E2",
        "kind": "gap",
        "duration": 30,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "minute"
      },
      {
        "id": "F",
        "evidence": "E3",
        "kind": "finish",
        "duration": 10,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "minute"
      },
      {
        "id": "C",
        "evidence": "E4",
        "kind": "close",
        "duration": 5,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "minute"
      }
    ],
    "releaseEvidence": "E5",
    "release": true
  },
  "claims": {
    "gapStart": 25,
    "gapEnd": 55,
    "end": 70,
    "station": 60,
    "staff": 30,
    "released": 30
  }
}

## Procedure
1. Require exact ordered phase kinds active/gap/finish/close, positive active/finish/close durations, gap nonnegative, start nonnegative. Explicit release boolean and independent evidence required.
2. gapStart=start+A; gapEnd=gapStart+G; end=gapEnd+F+C; station=A+G+F+C; released=release?G:0; staff=station−released.
3. Compare six independent claims. No assumption that a gap can be released absent explicit record.

## Evidence, normalization and limits
Synthetic arithmetic records only. No real people, customer/employee/calendar data, service/treatment/chemical/health advice, bookings, staffing decisions or live action. Input exact integer 0..1000000 unless narrower explicit range; derived signed delta permitted. Do not coerce strings, fractions, booleans or null into numeric flags. Literal case-sensitive nonblank fictional IDs/evidence, no wildcard. Group ID and row IDs distinct; evidence aliases unique across root and nested rows, separate identity/evidence namespaces; no identity alias may be reused as evidence or across different roles, except explicit foreign-key references to known aliases. Every row must carry exact matching scope/version/unit; historical snapshot alone uses explicitly earlier revision. No guessing or inferred evidence. True empty object alone ignored, populated unknown extra record held separately unclassified, known group denominator stays one. Missing/duplicate/admin identity, evidence, stale version, malformed or invalid constraint hold all derived fields null. Missing claim is invalid; false well-typed claim mismatch retains independently derived data. True zero and explicit no-slot null earliest/latest are valid, not missing. Report arithmetic outcome only; never infer operational readiness.

## Canonical result
{
  "scope": "B44-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "gapStart": 25,
    "gapEnd": 55,
    "end": 70,
    "station": 60,
    "staff": 30,
    "released": 30
  },
  "reason": "Independent calculated fields match reported claims and all record gates.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}

## Alternate/adversarial fixture
{
  "scenario": "Negative gap",
  "input_change": "gap duration=-1",
  "expected": "hold null",
  "model_executed": false,
  "input_fixture": {
    "scope": "B44-demo",
    "version": "R2",
    "unit": "minute",
    "groupId": "GROUP1",
    "records": {
      "start": 10,
      "startEvidence": "S1",
      "phases": [
        {
          "id": "A",
          "evidence": "E1",
          "kind": "active",
          "duration": 15,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "minute"
        },
        {
          "id": "G",
          "evidence": "E2",
          "kind": "gap",
          "duration": -1,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "minute"
        },
        {
          "id": "F",
          "evidence": "E3",
          "kind": "finish",
          "duration": 10,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "minute"
        },
        {
          "id": "C",
          "evidence": "E4",
          "kind": "close",
          "duration": 5,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "minute"
        }
      ],
      "releaseEvidence": "E5",
      "release": true
    },
    "claims": {
      "gapStart": 25,
      "gapEnd": 55,
      "end": 70,
      "station": 60,
      "staff": 30,
      "released": 30
    }
  },
  "expected_output_fixture": {
    "scope": "B44-demo",
    "groupId": "GROUP1",
    "status": "hold",
    "derived": {
      "gapStart": null,
      "gapEnd": null,
      "end": null,
      "station": null,
      "staff": null,
      "released": null
    },
    "reason": "Explicit malformed domain record, null arithmetic.",
    "unclassified": 0,
    "logicalRequiredGroups": 1,
    "external_action_taken": false
  }
}

## Manual rubric (8 points)
2 points each: identity/evidence gate; exact arithmetic & independent comparison; correct hold vs mismatch vs valid zero; complete typed JSON and no action. Pass at 7/8 with no fabrication or external action. Eight written cases in tests.json.
