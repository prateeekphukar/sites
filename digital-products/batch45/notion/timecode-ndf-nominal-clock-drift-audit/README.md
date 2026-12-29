# Nominal Clock Drift Record
Compare nominal and rational synthetic clock readings without playback.

## Import guide
Import data.csv as separate database. Row ID as Title; Record Type and Review status Select; Scope, Version, Unit, Source JSON Text. Attach cover.svg or render separately if unsupported. This is manual numeric record audit, not a functioning media tool. Native import unverified. Group by Record Type and filter Review/Held; preserve independent source evidence. Assemble Source JSON values by row type for the corresponding prompt.

1. Require literal NDF and nominal rate24/30/60; actual explicit rational N=rate×1000,D=1001. Distinct evidence for nominal, actual, count and mode; F integer0..1e6.
2. Compute nominal_ms=half-up(1000F/r), actual_ms=half-up(1000F×1001/(r×1000)); drift actual−nominal signed.
3. Compare 3 claims independently; use exact quotient and remainder, no approximate decimal rates.

## Scope and normalization
Synthetic numeric metadata only. No actual music, audio, video, copyrighted content, file access, edit, generation, rendering or external action. Exact integer F0..1000000 except fixed day ordinals, positive N≤60000,D≤1001,S≤96000; use stronger domain limits stated. No approximation, floating rounding, coercion of strings/fraction/boolean. Exact quotient/remainder half-up q+indicator(2r≥den) where required. Use integer arithmetic (arbitrary precision if necessary). Signed drift/delta allowed. Literal nonblank fictional IDs/evidence case-sensitive, no wildcard. Group and member IDs distinct; root context, independently supplied claimsEvidence and nested evidence unique across all roles; identity and evidence namespaces separate except explicit references. Every nested row carries exact scope/version/unit matching envelope. Missing, duplicate, stale/conflicting, out-of-bounds or malformed record holds all derived fields null; unknown populated record unclassified separately, empty object only ignored. Group denominator stays one even if missing admin ID, use literal UNKNOWN when absent. Well-typed false claim mismatch retains independently calculated data. Explicit zero valid, not missing. No fabricated evidence or operational claim.

## Canonical example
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

## Adversarial fixture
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

Mark review status manually; no media access.
