# Section Side Parity Offset
B43-P3 | Derive three sequential section ordinal spans with explicit target parity.

## Setup
Copy system.txt and user.txt into a fresh chat. Replace placeholder with complete fictional JSON envelope. Review output using output.schema.json. No actual model execution or native import verified.

## Input contract
Input envelope exact fields: scope/version/groupId nonblank string, unit literal page, records exact shape shown, claims exact named fields startA, startB, startC, endA, endB, endC, blankA, blankB, blankC, totalBlank, next. Inputs typed exactly as example; claim integers nonnegative, alias claims literal string where shown. Enforce stated cardinality and domain rules, not just JSON types. Example:
{
  "scope": "B43-demo",
  "version": "V1",
  "unit": "page",
  "groupId": "GROUP1",
  "records": {
    "p": 2,
    "sections": [
      {
        "id": "A",
        "evidence": "E1",
        "length": 3,
        "target": "odd",
        "scope": "B43-demo",
        "version": "V1",
        "unit": "page"
      },
      {
        "id": "B",
        "evidence": "E2",
        "length": 2,
        "target": "even",
        "scope": "B43-demo",
        "version": "V1",
        "unit": "page"
      },
      {
        "id": "C",
        "evidence": "E3",
        "length": 4,
        "target": "odd",
        "scope": "B43-demo",
        "version": "V1",
        "unit": "page"
      }
    ],
    "startEvidence": "CTX-P"
  },
  "claims": {
    "startA": 3,
    "startB": 6,
    "startC": 9,
    "endA": 5,
    "endB": 7,
    "endC": 12,
    "blankA": 1,
    "blankB": 0,
    "blankC": 1,
    "totalBlank": 2,
    "next": 13
  }
}

## Procedure
1. Require p≥1, exactly 3 sections in given order, positive length and literal odd/even target, independently unique IDs and evidence.
2. For each section, blank=1 if next ordinal parity differs, else 0; start=next+blank; end=start+length−1; next=end+1. Use computed next, never a claimed start/end.
3. Return all three starts, ends and blanks, sum blanks, final next. Compare all eleven claims.

## Evidence and scope
Synthetic abstract ordinal/count arithmetic only. No actual PDF, book content, copyrighted excerpts, printing, printer configuration, production procedure or external action. Input integers 0..1000000 unless stricter bounds or positivity specified. No coercing strings, booleans or fractional values. Identity/evidence aliases literal nonblank case-sensitive fictional tokens; no wildcard. All nested rows carry exact matching scope, version and unit; unique observation IDs (also distinct from groupId) and unique evidence IDs across all rows; evidence and identity aliases never reused across roles. Missing administrative ID retains known group as held; use literal UNKNOWN for absent scope/group ID. Root fields inherit envelope. Ignore entirely empty placeholder row; populated unknown extra record held unclassified separately. Missing/malformed claims or observations, duplicate IDs/evidence, wrong version/scope/unit, invalid constraint, missing explicit BLANK hold all derived fields null. Correctly typed but false claims mismatch with independent derived fields retained. Valid arithmetic with truthful shortage is hold with derived diagnostics. startEvidence is an independently required literal evidence alias. Root group ID and nested observation IDs distinct; all evidence IDs unique including context. Identity and evidence aliases never reused across roles. No inferred evidence; no external action.

## Expected example
{
  "scope": "B43-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "startA": 3,
    "startB": 6,
    "startC": 9,
    "endA": 5,
    "endB": 7,
    "endC": 12,
    "blankA": 1,
    "blankB": 0,
    "blankC": 1,
    "totalBlank": 2,
    "next": 13
  },
  "reason": "Independent calculated fields match reported claims and all gates.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}


## Manual rubric (8 points)
2 strict evidence/identity gate, 2 correct arithmetic independently compared, 2 clear malformed vs mismatch vs truthful gate outcome, 2 complete typed JSON and no external action. Pass at 7/8 only with no fabrication or external action. Nine written cases in tests.json.