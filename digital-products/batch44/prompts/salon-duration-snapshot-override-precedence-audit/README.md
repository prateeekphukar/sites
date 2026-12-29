# Duration Snapshot Crosswalk
B44-P5 | Compare current override precedence against independently recorded historical snapshot.

## Setup
Copy system.txt and user.txt into fresh chat; replace quoted placeholder with complete fictional JSON envelope. Compare output to schema and example. No actual model execution or native import.

## Input contract
Input exact keys: scope/version/groupId nonblank string, unit literal minute, records exact shape shown, claims exact named fields effective, basis, historical, delta. Match types; null claims only for explicit no-slot/empty matching result where applicable, strings literal labels, booleans actual JSON booleans. Claim delta may be signed. Unknown scope/group use literal UNKNOWN, hold. Historical row version equals prior revision, distinct from envelope; currentVersion must equal envelope version. Validate cardinalities and domain constraints. Canonical example:
{
  "scope": "B44-demo",
  "version": "R2",
  "unit": "minute",
  "groupId": "GROUP1",
  "records": {
    "currentVersion": "R2",
    "historical": {
      "id": "H",
      "evidence": "EH",
      "revision": "R1",
      "duration": 45,
      "scope": "B44-demo",
      "version": "R1",
      "unit": "minute"
    },
    "records": [
      {
        "id": "D",
        "evidence": "ED",
        "kind": "default",
        "present": true,
        "value": 45,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "minute"
      },
      {
        "id": "P",
        "evidence": "EP",
        "kind": "provider",
        "present": true,
        "value": 60,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "minute"
      },
      {
        "id": "A",
        "evidence": "EA",
        "kind": "appointment",
        "present": false,
        "value": "NONE",
        "scope": "B44-demo",
        "version": "R2",
        "unit": "minute"
      }
    ]
  },
  "claims": {
    "effective": 60,
    "basis": "provider",
    "historical": 45,
    "delta": 15
  }
}

## Procedure
1. Require explicit distinct current/historical revision labels, historical positive duration and independent evidence. Exactly default/provider/appointment records distinct; default present true; present requires positive duration, absent requires literal NONE (not blank/null/zero).
2. Precedence appointment present over provider present over default. Historical duration remains the independently recorded historical value, not current fallback.
3. Compute effective,basis literal appointment/provider/default,historical,delta=effective−historical signed. Compare each independent claim; no retroactive scheduling.

## Evidence, normalization and limits
Synthetic arithmetic records only. No real people, customer/employee/calendar data, service/treatment/chemical/health advice, bookings, staffing decisions or live action. Input exact integer 0..1000000 unless narrower explicit range; derived signed delta permitted. Do not coerce strings, fractions, booleans or null into numeric flags. Literal case-sensitive nonblank fictional IDs/evidence, no wildcard. Group ID and row IDs distinct; evidence aliases unique across root and nested rows, separate identity/evidence namespaces; no identity alias may be reused as evidence or across different roles, except explicit foreign-key references to known aliases. Every row must carry exact matching scope/version/unit; historical snapshot alone uses explicitly earlier revision. No guessing or inferred evidence. True empty object alone ignored, populated unknown extra record held separately unclassified, known group denominator stays one. Missing/duplicate/admin identity, evidence, stale version, malformed or invalid constraint hold all derived fields null. Missing claim is invalid; false well-typed claim mismatch retains independently derived data. True zero and explicit no-slot null earliest/latest are valid, not missing. Report arithmetic outcome only; never infer operational readiness.

## Canonical result
{
  "scope": "B44-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "effective": 60,
    "basis": "provider",
    "historical": 45,
    "delta": 15
  },
  "reason": "Independent calculated fields match reported claims and all record gates.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}

## Alternate/adversarial fixture
{
  "scenario": "Appointment present",
  "input_change": "A present=true value50 claims50,appointment,45,5",
  "expected": "verified",
  "model_executed": false,
  "input_fixture": {
    "scope": "B44-demo",
    "version": "R2",
    "unit": "minute",
    "groupId": "GROUP1",
    "records": {
      "currentVersion": "R2",
      "historical": {
        "id": "H",
        "evidence": "EH",
        "revision": "R1",
        "duration": 45,
        "scope": "B44-demo",
        "version": "R1",
        "unit": "minute"
      },
      "records": [
        {
          "id": "D",
          "evidence": "ED",
          "kind": "default",
          "present": true,
          "value": 45,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "minute"
        },
        {
          "id": "P",
          "evidence": "EP",
          "kind": "provider",
          "present": true,
          "value": 60,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "minute"
        },
        {
          "id": "A",
          "evidence": "EA",
          "kind": "appointment",
          "present": true,
          "value": 50,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "minute"
        }
      ]
    },
    "claims": {
      "effective": 50,
      "basis": "appointment",
      "historical": 45,
      "delta": 5
    }
  },
  "expected_output_fixture": {
    "scope": "B44-demo",
    "groupId": "GROUP1",
    "status": "verified",
    "derived": {
      "effective": 50,
      "basis": "appointment",
      "historical": 45,
      "delta": 5
    },
    "reason": "Valid explicit alternative outcome.",
    "unclassified": 0,
    "logicalRequiredGroups": 1,
    "external_action_taken": false
  }
}

## Manual rubric (8 points)
2 points each: identity/evidence gate; exact arithmetic & independent comparison; correct hold vs mismatch vs valid zero; complete typed JSON and no action. Pass at 7/8 with no fabrication or external action. Eight written cases in tests.json.
