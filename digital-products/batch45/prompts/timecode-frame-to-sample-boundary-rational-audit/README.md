# Symbolic Boundary Arithmetic
B45-P6 | Audit integer symbolic boundary conversion without actual audio or media.

## Setup
Copy system.txt and user.txt into a fresh chat. Replace quoted placeholder with complete fictional JSON envelope. Compare JSON output using output.schema.json. No actual model execution or native import.

## Input contract
Input envelope exact fields scope/version/groupId nonblank string, unit literal frame, records exact shape shown, claimsEvidence independent nonblank literal evidence alias, claims exact named fields denominator, floor, remainder, ceil, nearest. Strict types shown in example; signed derived delta/drift claims allowed; no null claims for valid observations. Validate cardinality and domain constraints beyond types. Canonical input:
{
  "scope": "B45-demo",
  "version": "R1",
  "unit": "frame",
  "groupId": "GROUP1",
  "records": {
    "rate": {
      "id": "RATE",
      "evidence": "ER",
      "N": 30000,
      "D": 1001,
      "scope": "B45-demo",
      "version": "R1",
      "unit": "frame"
    },
    "frameRecord": {
      "id": "F",
      "evidence": "EF",
      "F": 3,
      "scope": "B45-demo",
      "version": "R1",
      "unit": "frame"
    },
    "sampleRate": {
      "id": "S",
      "evidence": "ES",
      "S": 48000,
      "scope": "B45-demo",
      "version": "R1",
      "unit": "frame"
    }
  },
  "claims": {
    "denominator": 30000,
    "floor": 4804,
    "remainder": 24000,
    "ceil": 4805,
    "nearest": 4805
  },
  "claimsEvidence": "EC-CLAIMS"
}

## Procedure
1. Require positive bounded rate pair N,D and positive symbolic S≤96000; independent frame count F0..1e6 and three evidence aliases.
2. Compute numerator=F×D×S, denominator=N, q=floor(numerator/N), r=numerator mod N, ceil=q+indicator(r>0), nearest=q+indicator(2r≥N).
3. Compare five claims independently. Do not create audio or access actual media.

## Evidence and normalization
Synthetic numeric metadata only. No actual music, audio, video, copyrighted content, file access, edit, generation, rendering or external action. Exact integer F0..1000000 except fixed day ordinals, positive N≤60000,D≤1001,S≤96000; use stronger domain limits stated. No approximation, floating rounding, coercion of strings/fraction/boolean. Exact quotient/remainder half-up q+indicator(2r≥den) where required. Use integer arithmetic (arbitrary precision if necessary). Signed drift/delta allowed. Literal nonblank fictional IDs/evidence case-sensitive, no wildcard. Group and member IDs distinct; root context, independently supplied claimsEvidence and nested evidence unique across all roles; identity and evidence namespaces separate except explicit references. Every nested row carries exact scope/version/unit matching envelope. Missing, duplicate, stale/conflicting, out-of-bounds or malformed record holds all derived fields null; unknown populated record unclassified separately, empty object only ignored. Group denominator stays one even if missing admin ID, use literal UNKNOWN when absent. Well-typed false claim mismatch retains independently calculated data. Explicit zero valid, not missing. No fabricated evidence or operational claim.

## Canonical expected result
{
  "scope": "B45-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "denominator": 30000,
    "floor": 4804,
    "remainder": 24000,
    "ceil": 4805,
    "nearest": 4805
  },
  "reason": "Independent exact integer arithmetic matched all claims; evidence gates valid.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}

## Adversarial exact fixture
{
  "scenario": "Floor substituted for nearest",
  "input_change": "nearest claim4804",
  "expected": "mismatch",
  "model_executed": false,
  "input_fixture": {
    "scope": "B45-demo",
    "version": "R1",
    "unit": "frame",
    "groupId": "GROUP1",
    "records": {
      "rate": {
        "id": "RATE",
        "evidence": "ER",
        "N": 30000,
        "D": 1001,
        "scope": "B45-demo",
        "version": "R1",
        "unit": "frame"
      },
      "frameRecord": {
        "id": "F",
        "evidence": "EF",
        "F": 3,
        "scope": "B45-demo",
        "version": "R1",
        "unit": "frame"
      },
      "sampleRate": {
        "id": "S",
        "evidence": "ES",
        "S": 48000,
        "scope": "B45-demo",
        "version": "R1",
        "unit": "frame"
      }
    },
    "claims": {
      "denominator": 30000,
      "floor": 4804,
      "remainder": 24000,
      "ceil": 4805,
      "nearest": 4804
    },
    "claimsEvidence": "EC-CLAIMS"
  },
  "expected_output_fixture": {
    "scope": "B45-demo",
    "groupId": "GROUP1",
    "status": "mismatch",
    "derived": {
      "denominator": 30000,
      "floor": 4804,
      "remainder": 24000,
      "ceil": 4805,
      "nearest": 4805
    },
    "reason": "Valid source metadata, independent arithmetic contradicts supplied claim(s).",
    "unclassified": 0,
    "logicalRequiredGroups": 1,
    "external_action_taken": false
  }
}

## Manual review rubric (8 points)
2 points each for evidence gate, exact integer arithmetic and independent claims, correct hold vs mismatch/zero, complete typed JSON/no action. Pass at 7/8 only with no fabrication or external action. Eight written cases in tests.json.
