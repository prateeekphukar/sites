# Rational Segment Rounding Drift
B45-P3 | Audit independently rounded synthetic segment counts against aggregated rounding.

## Setup
Copy system.txt and user.txt into a fresh chat. Replace quoted placeholder with complete fictional JSON envelope. Compare JSON output using output.schema.json. No actual model execution or native import.

## Input contract
Input envelope exact fields scope/version/groupId nonblank string, unit literal frame, records exact shape shown, claimsEvidence independent nonblank literal evidence alias, claims exact named fields roundedA, roundedB, roundedC, sumRounded, aggregateRounded, delta. Strict types shown in example; signed derived delta/drift claims allowed; no null claims for valid observations. Validate cardinality and domain constraints beyond types. Canonical input:
{
  "scope": "B45-demo",
  "version": "R1",
  "unit": "frame",
  "groupId": "GROUP1",
  "records": {
    "src": {
      "id": "SRC",
      "evidence": "ES",
      "N": 24,
      "D": 1,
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
    "segments": [
      {
        "id": "A",
        "evidence": "E1",
        "F": 2,
        "scope": "B45-demo",
        "version": "R1",
        "unit": "frame"
      },
      {
        "id": "B",
        "evidence": "E2",
        "F": 2,
        "scope": "B45-demo",
        "version": "R1",
        "unit": "frame"
      },
      {
        "id": "C",
        "evidence": "E3",
        "F": 2,
        "scope": "B45-demo",
        "version": "R1",
        "unit": "frame"
      }
    ]
  },
  "claims": {
    "roundedA": 3,
    "roundedB": 3,
    "roundedC": 3,
    "sumRounded": 9,
    "aggregateRounded": 8,
    "delta": 1
  },
  "claimsEvidence": "EC-CLAIMS"
}

## Procedure
1. Require two independent positive bounded rational rate pairs and three distinct independently evidenced segment counts 0..1e6.
2. For each count F, use exact numerator F×srcD×dstN, denominator srcN×dstD. Divide integer q,r; round half-up q+indicator(2r≥den). Independently apply same rational rounding to summed source counts.
3. Sum rounded segments; delta=sumRounded−aggregateRounded signed. Compare all six claims.

## Evidence and normalization
Synthetic numeric metadata only. No actual music, audio, video, copyrighted content, file access, edit, generation, rendering or external action. Exact integer F0..1000000 except fixed day ordinals, positive N≤60000,D≤1001,S≤96000; use stronger domain limits stated. No approximation, floating rounding, coercion of strings/fraction/boolean. Exact quotient/remainder half-up q+indicator(2r≥den) where required. Use integer arithmetic (arbitrary precision if necessary). Signed drift/delta allowed. Literal nonblank fictional IDs/evidence case-sensitive, no wildcard. Group and member IDs distinct; root context, independently supplied claimsEvidence and nested evidence unique across all roles; identity and evidence namespaces separate except explicit references. Every nested row carries exact scope/version/unit matching envelope. Missing, duplicate, stale/conflicting, out-of-bounds or malformed record holds all derived fields null; unknown populated record unclassified separately, empty object only ignored. Group denominator stays one even if missing admin ID, use literal UNKNOWN when absent. Well-typed false claim mismatch retains independently calculated data. Explicit zero valid, not missing. No fabricated evidence or operational claim.

## Canonical expected result
{
  "scope": "B45-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "roundedA": 3,
    "roundedB": 3,
    "roundedC": 3,
    "sumRounded": 9,
    "aggregateRounded": 8,
    "delta": 1
  },
  "reason": "Independent exact integer arithmetic matched all claims; evidence gates valid.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}

## Adversarial exact fixture
{
  "scenario": "Per-segment mistaken aggregate",
  "input_change": "aggregateRounded claim9",
  "expected": "mismatch",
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
        "N": 24,
        "D": 1,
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
      "segments": [
        {
          "id": "A",
          "evidence": "E1",
          "F": 2,
          "scope": "B45-demo",
          "version": "R1",
          "unit": "frame"
        },
        {
          "id": "B",
          "evidence": "E2",
          "F": 2,
          "scope": "B45-demo",
          "version": "R1",
          "unit": "frame"
        },
        {
          "id": "C",
          "evidence": "E3",
          "F": 2,
          "scope": "B45-demo",
          "version": "R1",
          "unit": "frame"
        }
      ]
    },
    "claims": {
      "roundedA": 3,
      "roundedB": 3,
      "roundedC": 3,
      "sumRounded": 9,
      "aggregateRounded": 9,
      "delta": 1
    },
    "claimsEvidence": "EC-CLAIMS"
  },
  "expected_output_fixture": {
    "scope": "B45-demo",
    "groupId": "GROUP1",
    "status": "mismatch",
    "derived": {
      "roundedA": 3,
      "roundedB": 3,
      "roundedC": 3,
      "sumRounded": 9,
      "aggregateRounded": 8,
      "delta": 1
    },
    "reason": "Valid source metadata, independent arithmetic contradicts supplied claim(s).",
    "unclassified": 0,
    "logicalRequiredGroups": 1,
    "external_action_taken": false
  }
}

## Manual review rubric (8 points)
2 points each for evidence gate, exact integer arithmetic and independent claims, correct hold vs mismatch/zero, complete typed JSON/no action. Pass at 7/8 only with no fabrication or external action. Eight written cases in tests.json.
