# Parallel Span Provenance
B44-P4 | Review abstract ordered A→B and independent C intervals using recorded distinct resource aliases.

## Setup
Copy system.txt and user.txt into fresh chat; replace quoted placeholder with complete fictional JSON envelope. Compare output to schema and example. No actual model execution or native import.

## Input contract
Input exact keys: scope/version/groupId nonblank string, unit literal minute, records exact shape shown, claims exact named fields Aend, Bstart, Bend, Cend, elapsed, sum, overlap, observedBStartMismatches. Match types; null claims only for explicit no-slot/empty matching result where applicable, strings literal labels, booleans actual JSON booleans. Claim delta may be signed. Unknown scope/group use literal UNKNOWN, hold. Historical row version equals prior revision, distinct from envelope; currentVersion must equal envelope version. Validate cardinalities and domain constraints. Canonical example:
{
  "scope": "B44-demo",
  "version": "R2",
  "unit": "minute",
  "groupId": "GROUP1",
  "records": {
    "start": 10,
    "startEvidence": "START",
    "items": [
      {
        "id": "A",
        "evidence": "E1",
        "resource": "R1",
        "resourceEvidence": "ER1",
        "duration": 20,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "minute"
      },
      {
        "id": "B",
        "evidence": "E2",
        "resource": "R1",
        "resourceEvidence": "ER2",
        "duration": 35,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "minute"
      },
      {
        "id": "C",
        "evidence": "E3",
        "resource": "R2",
        "resourceEvidence": "ER3",
        "duration": 40,
        "scope": "B44-demo",
        "version": "R2",
        "unit": "minute"
      }
    ],
    "observedBStart": 30,
    "observedEvidence": "OBS"
  },
  "claims": {
    "Aend": 30,
    "Bstart": 30,
    "Bend": 65,
    "Cend": 50,
    "elapsed": 55,
    "sum": 95,
    "overlap": 40,
    "observedBStartMismatches": 0
  }
}

## Procedure
1. Require start nonnegative and exactly three listed phases, all positive durations; A and B use same fictional resource R1, C uses distinct R2, resource evidence independent for each item. Independent observed B start positive/nonnegative minute.
2. Compute Aend=s+A, Bstart=Aend, Bend=Bstart+B, Cend=s+C; elapsed=max(Bend,Cend)−s; sum=A+B+C; overlap=min(A+B,C).
3. Derive observedBStartMismatches=0 if observed equals computed Bstart, otherwise 1; compare all eight claims independently. Truthful observed mismatch count1 still yields mismatch, not malformed. Never infer operational readiness.

## Evidence, normalization and limits
Synthetic arithmetic records only. No real people, customer/employee/calendar data, service/treatment/chemical/health advice, bookings, staffing decisions or live action. Input exact integer 0..1000000 unless narrower explicit range; derived signed delta permitted. Do not coerce strings, fractions, booleans or null into numeric flags. Literal case-sensitive nonblank fictional IDs/evidence, no wildcard. Group ID and row IDs distinct; evidence aliases unique across root and nested rows, separate identity/evidence namespaces; no identity alias may be reused as evidence or across different roles, except explicit foreign-key references to known aliases. Every row must carry exact matching scope/version/unit; historical snapshot alone uses explicitly earlier revision. No guessing or inferred evidence. True empty object alone ignored, populated unknown extra record held separately unclassified, known group denominator stays one. Missing/duplicate/admin identity, evidence, stale version, malformed or invalid constraint hold all derived fields null. Missing claim is invalid; false well-typed claim mismatch retains independently derived data. True zero and explicit no-slot null earliest/latest are valid, not missing. Report arithmetic outcome only; never infer operational readiness.

## Canonical result
{
  "scope": "B44-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "Aend": 30,
    "Bstart": 30,
    "Bend": 65,
    "Cend": 50,
    "elapsed": 55,
    "sum": 95,
    "overlap": 40,
    "observedBStartMismatches": 0
  },
  "reason": "Independent calculated fields match reported claims and all record gates.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}

## Alternate/adversarial fixture
{
  "scenario": "Observed precedence mismatch",
  "input_change": "observedBStart=29, observedBStartMismatches claim=1",
  "expected": "mismatch, derived Bstart30 and observedBStartMismatches1",
  "model_executed": false,
  "input_fixture": {
    "scope": "B44-demo",
    "version": "R2",
    "unit": "minute",
    "groupId": "GROUP1",
    "records": {
      "start": 10,
      "startEvidence": "START",
      "items": [
        {
          "id": "A",
          "evidence": "E1",
          "resource": "R1",
          "resourceEvidence": "ER1",
          "duration": 20,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "minute"
        },
        {
          "id": "B",
          "evidence": "E2",
          "resource": "R1",
          "resourceEvidence": "ER2",
          "duration": 35,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "minute"
        },
        {
          "id": "C",
          "evidence": "E3",
          "resource": "R2",
          "resourceEvidence": "ER3",
          "duration": 40,
          "scope": "B44-demo",
          "version": "R2",
          "unit": "minute"
        }
      ],
      "observedBStart": 29,
      "observedEvidence": "OBS"
    },
    "claims": {
      "Aend": 30,
      "Bstart": 30,
      "Bend": 65,
      "Cend": 50,
      "elapsed": 55,
      "sum": 95,
      "overlap": 40,
      "observedBStartMismatches": 1
    }
  },
  "expected_output_fixture": {
    "scope": "B44-demo",
    "groupId": "GROUP1",
    "status": "mismatch",
    "derived": {
      "Aend": 30,
      "Bstart": 30,
      "Bend": 65,
      "Cend": 50,
      "elapsed": 55,
      "sum": 95,
      "overlap": 40,
      "observedBStartMismatches": 1
    },
    "reason": "Valid arithmetic; independently observed assignment or precedence contradicts the record rule.",
    "unclassified": 0,
    "logicalRequiredGroups": 1,
    "external_action_taken": false
  }
}

## Manual rubric (8 points)
2 points each: identity/evidence gate; exact arithmetic & independent comparison; correct hold vs mismatch vs valid zero; complete typed JSON and no action. Pass at 7/8 with no fabrication or external action. Nine written cases in tests.json.
