# Nominal Clock Drift Record
B45-P5 | Compare nominal and rational synthetic clock readings without playback.

## Setup
Copy system.txt and user.txt into a fresh chat. Replace quoted placeholder with complete fictional JSON envelope. Compare JSON output using output.schema.json. No actual model execution or native import.

## Input contract
Input envelope exact fields scope/version/groupId nonblank string, unit literal frame, records exact shape shown, claimsEvidence independent nonblank literal evidence alias, claims exact named fields nominal_ms, actual_ms, drift_ms. Strict types shown in example; signed derived delta/drift claims allowed; no null claims for valid observations. Validate cardinality and domain constraints beyond types. Canonical input:
{
  "scope": "B45-demo",
  "version": "R1",
  "unit": "frame",
  "groupId": "GROUP1",
  "records": {
    "nominal": {
      "id": "N",
      "evidence": "EN",
      "rate": 30,
      "scope": "B45-demo",
      "version": "R1",
      "unit": "frame"
    },
    "actual": {
      "id": "A",
      "evidence": "EA",
      "N": 30000,
      "D": 1001,
      "scope": "B45-demo",
      "version": "R1",
      "unit": "frame"
    },
    "count": {
      "id": "F",
      "evidence": "EF",
      "F": 108000,
      "scope": "B45-demo",
      "version": "R1",
      "unit": "frame"
    },
    "mode": "NDF",
    "modeEvidence": "EM"
  },
  "claims": {
    "nominal_ms": 3600000,
    "actual_ms": 3603600,
    "drift_ms": 3600
  },
  "claimsEvidence": "EC-CLAIMS"
}

## Procedure
1. Require literal NDF and nominal rate24/30/60; actual explicit rational N=rate×1000,D=1001. Distinct evidence for nominal, actual, count and mode; F integer0..1e6.
2. Compute nominal_ms=half-up(1000F/r), actual_ms=half-up(1000F×1001/(r×1000)); drift actual−nominal signed.
3. Compare 3 claims independently; use exact quotient and remainder, no approximate decimal rates.

## Evidence and normalization
Synthetic numeric metadata only. No actual music, audio, video, copyrighted content, file access, edit, generation, rendering or external action. Exact integer F0..1000000 except fixed day ordinals, positive N≤60000,D≤1001,S≤96000; use stronger domain limits stated. No approximation, floating rounding, coercion of strings/fraction/boolean. Exact quotient/remainder half-up q+indicator(2r≥den) where required. Use integer arithmetic (arbitrary precision if necessary). Signed drift/delta allowed. Literal nonblank fictional IDs/evidence case-sensitive, no wildcard. Group and member IDs distinct; root context, independently supplied claimsEvidence and nested evidence unique across all roles; identity and evidence namespaces separate except explicit references. Every nested row carries exact scope/version/unit matching envelope. Missing, duplicate, stale/conflicting, out-of-bounds or malformed record holds all derived fields null; unknown populated record unclassified separately, empty object only ignored. Group denominator stays one even if missing admin ID, use literal UNKNOWN when absent. Well-typed false claim mismatch retains independently calculated data. Explicit zero valid, not missing. No fabricated evidence or operational claim.

## Canonical expected result
{
  "scope": "B45-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "nominal_ms": 3600000,
    "actual_ms": 3603600,
    "drift_ms": 3600
  },
  "reason": "Independent exact integer arithmetic matched all claims; evidence gates valid.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}

## Adversarial exact fixture
{
  "scenario": "Nominal-only claim",
  "input_change": "drift_ms claim0",
  "expected": "mismatch",
  "model_executed": false,
  "input_fixture": {
    "scope": "B45-demo",
    "version": "R1",
    "unit": "frame",
    "groupId": "GROUP1",
    "records": {
      "nominal": {
        "id": "N",
        "evidence": "EN",
        "rate": 30,
        "scope": "B45-demo",
        "version": "R1",
        "unit": "frame"
      },
      "actual": {
        "id": "A",
        "evidence": "EA",
        "N": 30000,
        "D": 1001,
        "scope": "B45-demo",
        "version": "R1",
        "unit": "frame"
      },
      "count": {
        "id": "F",
        "evidence": "EF",
        "F": 108000,
        "scope": "B45-demo",
        "version": "R1",
        "unit": "frame"
      },
      "mode": "NDF",
      "modeEvidence": "EM"
    },
    "claims": {
      "nominal_ms": 3600000,
      "actual_ms": 3603600,
      "drift_ms": 0
    },
    "claimsEvidence": "EC-CLAIMS"
  },
  "expected_output_fixture": {
    "scope": "B45-demo",
    "groupId": "GROUP1",
    "status": "mismatch",
    "derived": {
      "nominal_ms": 3600000,
      "actual_ms": 3603600,
      "drift_ms": 3600
    },
    "reason": "Valid source metadata, independent arithmetic contradicts supplied claim(s).",
    "unclassified": 0,
    "logicalRequiredGroups": 1,
    "external_action_taken": false
  }
}

## Manual review rubric (8 points)
2 points each for evidence gate, exact integer arithmetic and independent claims, correct hold vs mismatch/zero, complete typed JSON/no action. Pass at 7/8 only with no fabrication or external action. Eight written cases in tests.json.
