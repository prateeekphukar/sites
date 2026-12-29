# Drop Label Index Record
B45-P1 | Synthetic label-index arithmetic under explicitly declared nominal 30, actual 30000/1001 and DF convention.

## Setup
Copy system.txt and user.txt into a fresh chat. Replace quoted placeholder with complete fictional JSON envelope. Compare JSON output using output.schema.json. No actual model execution or native import.

## Input contract
Input envelope exact fields scope/version/groupId nonblank string, unit literal frame, records exact shape shown, claimsEvidence independent nonblank literal evidence alias, claims exact named fields totalMinutes, nominalIndex, skip, index. Strict types shown in example; signed derived delta/drift claims allowed; no null claims for valid observations. Validate cardinality and domain constraints beyond types. Canonical input:
{
  "scope": "B45-demo",
  "version": "R1",
  "unit": "frame",
  "groupId": "GROUP1",
  "records": {
    "nominal": 30,
    "numerator": 30000,
    "denominator": 1001,
    "mode": "DF",
    "rateEvidence": "ER",
    "label": {
      "id": "L",
      "evidence": "EL",
      "h": 0,
      "m": 10,
      "s": 0,
      "f": 0,
      "scope": "B45-demo",
      "version": "R1",
      "unit": "frame"
    }
  },
  "claims": {
    "totalMinutes": 10,
    "nominalIndex": 18000,
    "skip": 18,
    "index": 17982
  },
  "claimsEvidence": "EC-CLAIMS"
}

## Procedure
1. Require exact nominal/value rational/mode, h0..23,m/s0..59,f0..29 and independent rate and label evidence.
2. Reject skipped labels s=0, m mod10≠0, f<2. Compute T=60h+m; N=(3600h+60m+s)×30+f; skip=2×(T−floor(T/10)); index=N−skip.
3. Compare T, N, skip and index independently, no rounding or media processing.

## Evidence and normalization
Synthetic numeric metadata only. No actual music, audio, video, copyrighted content, file access, edit, generation, rendering or external action. Exact integer F0..1000000 except fixed day ordinals, positive N≤60000,D≤1001,S≤96000; use stronger domain limits stated. No approximation, floating rounding, coercion of strings/fraction/boolean. Exact quotient/remainder half-up q+indicator(2r≥den) where required. Use integer arithmetic (arbitrary precision if necessary). Signed drift/delta allowed. Literal nonblank fictional IDs/evidence case-sensitive, no wildcard. Group and member IDs distinct; root context, independently supplied claimsEvidence and nested evidence unique across all roles; identity and evidence namespaces separate except explicit references. Every nested row carries exact scope/version/unit matching envelope. Missing, duplicate, stale/conflicting, out-of-bounds or malformed record holds all derived fields null; unknown populated record unclassified separately, empty object only ignored. Group denominator stays one even if missing admin ID, use literal UNKNOWN when absent. Well-typed false claim mismatch retains independently calculated data. Explicit zero valid, not missing. No fabricated evidence or operational claim.

## Canonical expected result
{
  "scope": "B45-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "totalMinutes": 10,
    "nominalIndex": 18000,
    "skip": 18,
    "index": 17982
  },
  "reason": "Independent exact integer arithmetic matched all claims; evidence gates valid.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}

## Adversarial exact fixture
{
  "scenario": "Skipped label",
  "input_change": "label 00:01:00;00",
  "expected": "hold null",
  "model_executed": false,
  "input_fixture": {
    "scope": "B45-demo",
    "version": "R1",
    "unit": "frame",
    "groupId": "GROUP1",
    "records": {
      "nominal": 30,
      "numerator": 30000,
      "denominator": 1001,
      "mode": "DF",
      "rateEvidence": "ER",
      "label": {
        "id": "L",
        "evidence": "EL",
        "h": 0,
        "m": 1,
        "s": 0,
        "f": 0,
        "scope": "B45-demo",
        "version": "R1",
        "unit": "frame"
      }
    },
    "claims": {
      "totalMinutes": 10,
      "nominalIndex": 18000,
      "skip": 18,
      "index": 17982
    },
    "claimsEvidence": "EC-CLAIMS"
  },
  "expected_output_fixture": {
    "scope": "B45-demo",
    "groupId": "GROUP1",
    "status": "hold",
    "derived": {
      "totalMinutes": null,
      "nominalIndex": null,
      "skip": null,
      "index": null
    },
    "reason": "Explicit invalid domain condition; all arithmetic null.",
    "unclassified": 0,
    "logicalRequiredGroups": 1,
    "external_action_taken": false
  }
}

## Manual review rubric (8 points)
2 points each for evidence gate, exact integer arithmetic and independent claims, correct hold vs mismatch/zero, complete typed JSON/no action. Pass at 7/8 only with no fabrication or external action. Eight written cases in tests.json.
