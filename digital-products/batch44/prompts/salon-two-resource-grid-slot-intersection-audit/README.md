# Resource Grid Intersection
B44-P2 | Count synthetic grid-constrained interval starts with complete duration.

## Setup
Copy system.txt and user.txt into fresh chat; replace quoted placeholder with complete fictional JSON envelope. Compare output to schema and example. No actual model execution or native import.

## Input contract
Input exact keys: scope/version/groupId nonblank string, unit literal minute, records exact shape shown, claims exact named fields lo, hi, count, earliest, latest. Match types; null claims only for explicit no-slot/empty matching result where applicable, strings literal labels, booleans actual JSON booleans. Claim delta may be signed. Unknown scope/group use literal UNKNOWN, hold. Historical row version equals prior revision, distinct from envelope; currentVersion must equal envelope version. Validate cardinalities and domain constraints. Canonical example:
{
  "scope": "B44-demo",
  "version": "R2",
  "unit": "minute",
  "groupId": "GROUP1",
  "records": {
    "resources": [
      {
        "id": "STAFF",
        "evidence": "E1",
        "kind": "staff",
        "start": 10,
        "end": 90,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "minute"
      },
      {
        "id": "STATION",
        "evidence": "E2",
        "kind": "station",
        "start": 25,
        "end": 100,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "minute"
      }
    ],
    "duration": 30,
    "grid": 15,
    "origin": 0,
    "durationEvidence": "E4",
    "originEvidence": "EO",
    "stepEvidence": "EG"
  },
  "claims": {
    "lo": 25,
    "hi": 90,
    "count": 3,
    "earliest": 30,
    "latest": 60
  }
}

## Procedure
1. Require exactly two separately evidenced distinct resource aliases, kinds staff/station, half-open start<end bounded minutes, D and g positive, origin integer0..1000000; distinct independent originEvidence, stepEvidence and durationEvidence, no wildcard and no reused root/nested IDs.
2. lo=max(starts); hi=min(ends). Enumerate grid points t=origin+kg for integer k (including negative k), lo≤t and t+D≤hi. Use ceil division for first candidate and floor division for last.
3. count number of valid grid points; earliest/latest null when count=0 (valid explicit no-slot). Compare all five claims; no actual availability claim.

## Evidence, normalization and limits
Synthetic arithmetic records only. No real people, customer/employee/calendar data, service/treatment/chemical/health advice, bookings, staffing decisions or live action. Input exact integer 0..1000000 unless narrower explicit range; derived signed delta permitted. Do not coerce strings, fractions, booleans or null into numeric flags. Literal case-sensitive nonblank fictional IDs/evidence, no wildcard. Group ID and row IDs distinct; evidence aliases unique across root and nested rows, separate identity/evidence namespaces; no identity alias may be reused as evidence or across different roles, except explicit foreign-key references to known aliases. Every row must carry exact matching scope/version/unit; historical snapshot alone uses explicitly earlier revision. No guessing or inferred evidence. True empty object alone ignored, populated unknown extra record held separately unclassified, known group denominator stays one. Missing/duplicate/admin identity, evidence, stale version, malformed or invalid constraint hold all derived fields null. Missing claim is invalid; false well-typed claim mismatch retains independently derived data. True zero and explicit no-slot null earliest/latest are valid, not missing. Report arithmetic outcome only; never infer operational readiness.

## Canonical result
{
  "scope": "B44-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "lo": 25,
    "hi": 90,
    "count": 3,
    "earliest": 30,
    "latest": 60
  },
  "reason": "Independent calculated fields match reported claims and all record gates.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}

## Alternate/adversarial fixture
{
  "scenario": "Zero slots",
  "input_change": "duration=70, claims25,90,0,null,null",
  "expected": "verified no-slot",
  "model_executed": false,
  "input_fixture": {
    "scope": "B44-demo",
    "version": "R2",
    "unit": "minute",
    "groupId": "GROUP1",
    "records": {
      "resources": [
        {
          "id": "STAFF",
          "evidence": "E1",
          "kind": "staff",
          "start": 10,
          "end": 90,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "minute"
        },
        {
          "id": "STATION",
          "evidence": "E2",
          "kind": "station",
          "start": 25,
          "end": 100,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "minute"
        }
      ],
      "duration": 70,
      "grid": 15,
      "origin": 0,
      "durationEvidence": "E4",
      "originEvidence": "EO",
      "stepEvidence": "EG"
    },
    "claims": {
      "lo": 25,
      "hi": 90,
      "count": 0,
      "earliest": null,
      "latest": null
    }
  },
  "expected_output_fixture": {
    "scope": "B44-demo",
    "groupId": "GROUP1",
    "status": "verified",
    "derived": {
      "lo": 25,
      "hi": 90,
      "count": 0,
      "earliest": null,
      "latest": null
    },
    "reason": "Valid explicit alternative outcome.",
    "unclassified": 0,
    "logicalRequiredGroups": 1,
    "external_action_taken": false
  }
}

## Manual rubric (8 points)
2 points each: identity/evidence gate; exact arithmetic & independent comparison; correct hold vs mismatch vs valid zero; complete typed JSON and no action. Pass at 7/8 with no fabrication or external action. Nine written cases in tests.json.
