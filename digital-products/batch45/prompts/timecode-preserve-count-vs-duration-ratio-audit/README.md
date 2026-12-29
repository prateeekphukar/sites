# Count vs Duration Ratio
B45-P4 | Contrast independent symbolic count-preservation and duration-preservation arithmetic.

## Setup
Copy system.txt and user.txt into a fresh chat. Replace quoted placeholder with complete fictional JSON envelope. Compare JSON output using output.schema.json. No actual model execution or native import.

## Input contract
Input envelope exact fields scope/version/groupId nonblank string, unit literal frame, records exact shape shown, claimsEvidence independent nonblank literal evidence alias, claims exact named fields target, source_ms, unchanged_ms, delta_ms. Strict types shown in example; signed derived delta/drift claims allowed; no null claims for valid observations. Validate cardinality and domain constraints beyond types. Canonical input:
{
  "scope": "B45-demo",
  "version": "R1",
  "unit": "frame",
  "groupId": "GROUP1",
  "records": {
    "src": {
      "id": "SRC",
      "evidence": "ES",
      "N": 24000,
      "D": 1001,
      "scope": "B45-demo",
      "version": "R1",
      "unit": "frame"
    },
    "dst": {
      "id": "DST",
      "evidence": "ED",
      "N": 25,
      "D": 1,
      "scope": "B45-demo",
      "version": "R1",
      "unit": "frame"
    },
    "frameRecord": {
      "id": "F",
      "evidence": "EF",
      "F": 24000,
      "scope": "B45-demo",
      "version": "R1",
      "unit": "frame"
    }
  },
  "claims": {
    "target": 25025,
    "source_ms": 1001000,
    "unchanged_ms": 960000,
    "delta_ms": -41000
  },
  "claimsEvidence": "EC-CLAIMS"
}

## Procedure
1. Require two distinct positive rational rates, count F integer0..1e6 independently evidenced.
2. Compute target=half-up(F×srcD×dstN/(srcN×dstD)), source_ms=half-up(F×srcD×1000/srcN), unchanged_ms=half-up(F×dstD×1000/dstN). Use quotient and remainder exactly; delta=unchanged_ms−source_ms.
3. Compare each of four claims; no conversion of actual files or playback recommendation.

## Evidence and normalization
Synthetic numeric metadata only. No actual music, audio, video, copyrighted content, file access, edit, generation, rendering or external action. Exact integer F0..1000000 except fixed day ordinals, positive N≤60000,D≤1001,S≤96000; use stronger domain limits stated. No approximation, floating rounding, coercion of strings/fraction/boolean. Exact quotient/remainder half-up q+indicator(2r≥den) where required. Use integer arithmetic (arbitrary precision if necessary). Signed drift/delta allowed. Literal nonblank fictional IDs/evidence case-sensitive, no wildcard. Group and member IDs distinct; root context, independently supplied claimsEvidence and nested evidence unique across all roles; identity and evidence namespaces separate except explicit references. Every nested row carries exact scope/version/unit matching envelope. Missing, duplicate, stale/conflicting, out-of-bounds or malformed record holds all derived fields null; unknown populated record unclassified separately, empty object only ignored. Group denominator stays one even if missing admin ID, use literal UNKNOWN when absent. Well-typed false claim mismatch retains independently calculated data. Explicit zero valid, not missing. No fabricated evidence or operational claim.

## Canonical expected result
{
  "scope": "B45-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "target": 25025,
    "source_ms": 1001000,
    "unchanged_ms": 960000,
    "delta_ms": -41000
  },
  "reason": "Independent exact integer arithmetic matched all claims; evidence gates valid.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}

## Adversarial exact fixture
{
  "scenario": "Destination changed",
  "input_change": "dst N30 D1, original claims unchanged",
  "expected": "mismatch; 30030,1001000,800000,-201000",
  "model_executed": false,
  "input_fixture": {
    "scope": "B45-demo",
    "version": "R1",
    "unit": "frame",
    "groupId": "GROUP1",
    "records": {
      "src": {
        "id": "SRC",
        "evidence": "ES",
        "N": 24000,
        "D": 1001,
        "scope": "B45-demo",
        "version": "R1",
        "unit": "frame"
      },
      "dst": {
        "id": "DST",
        "evidence": "ED",
        "N": 30,
        "D": 1,
        "scope": "B45-demo",
        "version": "R1",
        "unit": "frame"
      },
      "frameRecord": {
        "id": "F",
        "evidence": "EF",
        "F": 24000,
        "scope": "B45-demo",
        "version": "R1",
        "unit": "frame"
      }
    },
    "claims": {
      "target": 25025,
      "source_ms": 1001000,
      "unchanged_ms": 960000,
      "delta_ms": -41000
    },
    "claimsEvidence": "EC-CLAIMS"
  },
  "expected_output_fixture": {
    "scope": "B45-demo",
    "groupId": "GROUP1",
    "status": "mismatch",
    "derived": {
      "target": 30030,
      "source_ms": 1001000,
      "unchanged_ms": 800000,
      "delta_ms": -201000
    },
    "reason": "Valid source metadata, independent arithmetic contradicts supplied claim(s).",
    "unclassified": 0,
    "logicalRequiredGroups": 1,
    "external_action_taken": false
  }
}

## Manual review rubric (8 points)
2 points each for evidence gate, exact integer arithmetic and independent claims, correct hold vs mismatch/zero, complete typed JSON/no action. Pass at 7/8 only with no fabrication or external action. Eight written cases in tests.json.
