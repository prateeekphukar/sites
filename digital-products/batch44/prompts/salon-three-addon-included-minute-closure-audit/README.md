# Included Minute Closure
B44-P6 | Audit independently recorded add-on quantities and included flags.

## Setup
Copy system.txt and user.txt into fresh chat; replace quoted placeholder with complete fictional JSON envelope. Compare output to schema and example. No actual model execution or native import.

## Input contract
Input exact keys: scope/version/groupId nonblank string, unit literal minute, records exact shape shown, claims exact named fields extraA, extraB, extraC, added, total, selected, included. Match types; null claims only for explicit no-slot/empty matching result where applicable, strings literal labels, booleans actual JSON booleans. Claim delta may be signed. Unknown scope/group use literal UNKNOWN, hold. Historical row version equals prior revision, distinct from envelope; currentVersion must equal envelope version. Validate cardinalities and domain constraints. Canonical example:
{
  "scope": "B44-demo",
  "version": "R2",
  "unit": "minute",
  "groupId": "GROUP1",
  "records": {
    "base": 40,
    "baseEvidence": "BASE",
    "rows": [
      {
        "id": "A",
        "evidence": "E1",
        "eligible": 1,
        "included": 1,
        "qty": 1,
        "unitMinutes": 10,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "minute"
      },
      {
        "id": "B",
        "evidence": "E2",
        "eligible": 1,
        "included": 0,
        "qty": 2,
        "unitMinutes": 5,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "minute"
      },
      {
        "id": "C",
        "evidence": "E3",
        "eligible": 1,
        "included": 0,
        "qty": 0,
        "unitMinutes": 8,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "minute"
      }
    ]
  },
  "claims": {
    "extraA": 0,
    "extraB": 10,
    "extraC": 0,
    "added": 10,
    "total": 50,
    "selected": 3,
    "included": 1
  }
}

## Procedure
1. Require base positive; exactly three distinct aliases/evidence rows; eligible and included flags integers0/1, qty nonnegative integer, unitMinutes positive, explicit independent base evidence.
2. Reject qty>0 where eligible=0 and included=1 where eligible=0. Extra_i=qty×unitMinutes×(1−included). Selected is sum quantities, not row count. Included is sum quantities with included flag1.
3. Compute extras individually, added=sum extras, total=base+added, selected and included counts. Compare all seven claims; do not treat as a real treatment/service or booking duration.

## Evidence, normalization and limits
Synthetic arithmetic records only. No real people, customer/employee/calendar data, service/treatment/chemical/health advice, bookings, staffing decisions or live action. Input exact integer 0..1000000 unless narrower explicit range; derived signed delta permitted. Do not coerce strings, fractions, booleans or null into numeric flags. Literal case-sensitive nonblank fictional IDs/evidence, no wildcard. Group ID and row IDs distinct; evidence aliases unique across root and nested rows, separate identity/evidence namespaces; no identity alias may be reused as evidence or across different roles, except explicit foreign-key references to known aliases. Every row must carry exact matching scope/version/unit; historical snapshot alone uses explicitly earlier revision. No guessing or inferred evidence. True empty object alone ignored, populated unknown extra record held separately unclassified, known group denominator stays one. Missing/duplicate/admin identity, evidence, stale version, malformed or invalid constraint hold all derived fields null. Missing claim is invalid; false well-typed claim mismatch retains independently derived data. True zero and explicit no-slot null earliest/latest are valid, not missing. Report arithmetic outcome only; never infer operational readiness.

## Canonical result
{
  "scope": "B44-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "extraA": 0,
    "extraB": 10,
    "extraC": 0,
    "added": 10,
    "total": 50,
    "selected": 3,
    "included": 1
  },
  "reason": "Independent calculated fields match reported claims and all record gates.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}

## Alternate/adversarial fixture
{
  "scenario": "Ineligible selected",
  "input_change": "B eligible=0 qty2",
  "expected": "hold null",
  "model_executed": false,
  "input_fixture": {
    "scope": "B44-demo",
    "version": "R2",
    "unit": "minute",
    "groupId": "GROUP1",
    "records": {
      "base": 40,
      "baseEvidence": "BASE",
      "rows": [
        {
          "id": "A",
          "evidence": "E1",
          "eligible": 1,
          "included": 1,
          "qty": 1,
          "unitMinutes": 10,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "minute"
        },
        {
          "id": "B",
          "evidence": "E2",
          "eligible": 0,
          "included": 0,
          "qty": 2,
          "unitMinutes": 5,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "minute"
        },
        {
          "id": "C",
          "evidence": "E3",
          "eligible": 1,
          "included": 0,
          "qty": 0,
          "unitMinutes": 8,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "minute"
        }
      ]
    },
    "claims": {
      "extraA": 0,
      "extraB": 10,
      "extraC": 0,
      "added": 10,
      "total": 50,
      "selected": 3,
      "included": 1
    }
  },
  "expected_output_fixture": {
    "scope": "B44-demo",
    "groupId": "GROUP1",
    "status": "hold",
    "derived": {
      "extraA": null,
      "extraB": null,
      "extraC": null,
      "added": null,
      "total": null,
      "selected": null,
      "included": null
    },
    "reason": "Explicit malformed domain record, null arithmetic.",
    "unclassified": 0,
    "logicalRequiredGroups": 1,
    "external_action_taken": false
  }
}

## Manual rubric (8 points)
2 points each: identity/evidence gate; exact arithmetic & independent comparison; correct hold vs mismatch vs valid zero; complete typed JSON and no action. Pass at 7/8 with no fabrication or external action. Eight written cases in tests.json.
