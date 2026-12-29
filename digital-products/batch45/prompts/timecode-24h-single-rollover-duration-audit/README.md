# Single Rollover Duration Record
B45-P2 | Compare independent day-boundary frame ordinals under fixed NDF24 convention.

## Setup
Copy system.txt and user.txt into a fresh chat. Replace quoted placeholder with complete fictional JSON envelope. Compare JSON output using output.schema.json. No actual model execution or native import.

## Input contract
Input envelope exact fields scope/version/groupId nonblank string, unit literal frame, records exact shape shown, claimsEvidence independent nonblank literal evidence alias, claims exact named fields normalizedEnd, exclusive, inclusive. Strict types shown in example; signed derived delta/drift claims allowed; no null claims for valid observations. Validate cardinality and domain constraints beyond types. Canonical input:
{
  "scope": "B45-demo",
  "version": "R1",
  "unit": "frame",
  "groupId": "GROUP1",
  "records": {
    "mode": "NDF24",
    "modeEvidence": "EM",
    "records": [
      {
        "id": "START",
        "evidence": "ES",
        "kind": "start",
        "index": 2073599,
        "scope": "B45-demo",
        "version": "R1",
        "unit": "frame"
      },
      {
        "id": "END",
        "evidence": "EE",
        "kind": "end",
        "index": 1,
        "scope": "B45-demo",
        "version": "R1",
        "unit": "frame"
      }
    ],
    "wrap": true,
    "wrapEvidence": "EW"
  },
  "claims": {
    "normalizedEnd": 2073601,
    "exclusive": 2,
    "inclusive": 3
  },
  "claimsEvidence": "EC-CLAIMS"
}

## Procedure
1. Require literal NDF24 day size 2073600; two unique independently evidenced records start/end, indices0..2073599. Wrap literal boolean separately evidenced.
2. Require wrap=true exactly when end<start; otherwise false. Add 2073600 to end only for true wrap. exclusive=normalizedEnd−start; inclusive=exclusive+1.
3. Compare three claims independently; no multiple-day inference.

## Evidence and normalization
Synthetic numeric metadata only. No actual music, audio, video, copyrighted content, file access, edit, generation, rendering or external action. Exact integer F0..1000000 except fixed day ordinals, positive N≤60000,D≤1001,S≤96000; use stronger domain limits stated. No approximation, floating rounding, coercion of strings/fraction/boolean. Exact quotient/remainder half-up q+indicator(2r≥den) where required. Use integer arithmetic (arbitrary precision if necessary). Signed drift/delta allowed. Literal nonblank fictional IDs/evidence case-sensitive, no wildcard. Group and member IDs distinct; root context, independently supplied claimsEvidence and nested evidence unique across all roles; identity and evidence namespaces separate except explicit references. Every nested row carries exact scope/version/unit matching envelope. Missing, duplicate, stale/conflicting, out-of-bounds or malformed record holds all derived fields null; unknown populated record unclassified separately, empty object only ignored. Group denominator stays one even if missing admin ID, use literal UNKNOWN when absent. Well-typed false claim mismatch retains independently calculated data. Explicit zero valid, not missing. No fabricated evidence or operational claim.

## Canonical expected result
{
  "scope": "B45-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "normalizedEnd": 2073601,
    "exclusive": 2,
    "inclusive": 3
  },
  "reason": "Independent exact integer arithmetic matched all claims; evidence gates valid.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}

## Adversarial exact fixture
{
  "scenario": "Unauthorized wrap",
  "input_change": "wrap=false",
  "expected": "hold null",
  "model_executed": false,
  "input_fixture": {
    "scope": "B45-demo",
    "version": "R1",
    "unit": "frame",
    "groupId": "GROUP1",
    "records": {
      "mode": "NDF24",
      "modeEvidence": "EM",
      "records": [
        {
          "id": "START",
          "evidence": "ES",
          "kind": "start",
          "index": 2073599,
          "scope": "B45-demo",
          "version": "R1",
          "unit": "frame"
        },
        {
          "id": "END",
          "evidence": "EE",
          "kind": "end",
          "index": 1,
          "scope": "B45-demo",
          "version": "R1",
          "unit": "frame"
        }
      ],
      "wrap": false,
      "wrapEvidence": "EW"
    },
    "claims": {
      "normalizedEnd": 2073601,
      "exclusive": 2,
      "inclusive": 3
    },
    "claimsEvidence": "EC-CLAIMS"
  },
  "expected_output_fixture": {
    "scope": "B45-demo",
    "groupId": "GROUP1",
    "status": "hold",
    "derived": {
      "normalizedEnd": null,
      "exclusive": null,
      "inclusive": null
    },
    "reason": "Explicit invalid domain condition; all arithmetic null.",
    "unclassified": 0,
    "logicalRequiredGroups": 1,
    "external_action_taken": false
  }
}

## Manual review rubric (8 points)
2 points each for evidence gate, exact integer arithmetic and independent claims, correct hold vs mismatch/zero, complete typed JSON/no action. Pass at 7/8 only with no fabrication or external action. Eight written cases in tests.json.
