# Two Pass Permutation Record
B43-P4 | Compare independent three-leaf ordinal observations with reverse permutation.

## Setup
Copy system.txt and user.txt into a fresh chat. Replace placeholder with complete fictional JSON envelope. Review output using output.schema.json. No actual model execution or native import verified.

## Input contract
Input envelope exact fields: scope/version/groupId nonblank string, unit literal leaf, records exact shape shown, claims exact named fields expected1, expected2, expected3, matches, mismatches. Inputs typed exactly as example; claim integers nonnegative, alias claims literal string where shown. Enforce stated cardinality and domain rules, not just JSON types. Example:
{
  "scope": "B43-demo",
  "version": "V1",
  "unit": "leaf",
  "groupId": "GROUP1",
  "records": {
    "rule": "reverse",
    "first": [
      {
        "id": "F1",
        "evidence": "E1",
        "leaf": "A",
        "scope": "B43-demo",
        "version": "V1",
        "unit": "leaf"
      },
      {
        "id": "F2",
        "evidence": "E2",
        "leaf": "B",
        "scope": "B43-demo",
        "version": "V1",
        "unit": "leaf"
      },
      {
        "id": "F3",
        "evidence": "E3",
        "leaf": "C",
        "scope": "B43-demo",
        "version": "V1",
        "unit": "leaf"
      }
    ],
    "second": [
      {
        "id": "S1",
        "evidence": "E4",
        "leaf": "C",
        "scope": "B43-demo",
        "version": "V1",
        "unit": "leaf"
      },
      {
        "id": "S2",
        "evidence": "E5",
        "leaf": "B",
        "scope": "B43-demo",
        "version": "V1",
        "unit": "leaf"
      },
      {
        "id": "S3",
        "evidence": "E6",
        "leaf": "A",
        "scope": "B43-demo",
        "version": "V1",
        "unit": "leaf"
      }
    ]
  },
  "claims": {
    "expected1": "C",
    "expected2": "B",
    "expected3": "A",
    "matches": 3,
    "mismatches": 0
  }
}

## Procedure
1. Require literal reverse rule and exactly 3 rows in each independently evidenced pass. All six observation/evidence IDs unique; first and second each contain three distinct leaf aliases and identical alias set.
2. Expected second pass is reverse first order; compare by ordinal position, count matches and mismatches.
3. Return three expected aliases and both counts. Compare claims. Nonzero mismatch count is mismatch even if count claim truthful.

## Evidence and scope
Synthetic abstract ordinal/count arithmetic only. No actual PDF, book content, copyrighted excerpts, printing, printer configuration, production procedure or external action. Input integers 0..1000000 unless stricter bounds or positivity specified. No coercing strings, booleans or fractional values. Identity/evidence aliases literal nonblank case-sensitive fictional tokens; no wildcard. All nested rows carry exact matching scope, version and unit; unique observation IDs (also distinct from groupId) and unique evidence IDs across all rows; evidence and identity aliases never reused across roles. Missing administrative ID retains known group as held; use literal UNKNOWN for absent scope/group ID. Root fields inherit envelope. Ignore entirely empty placeholder row; populated unknown extra record held unclassified separately. Missing/malformed claims or observations, duplicate IDs/evidence, wrong version/scope/unit, invalid constraint, missing explicit BLANK hold all derived fields null. Correctly typed but false claims mismatch with independent derived fields retained. Valid arithmetic with truthful shortage is hold with derived diagnostics. No inferred evidence; no external action.

## Expected example
{
  "scope": "B43-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "expected1": "C",
    "expected2": "B",
    "expected3": "A",
    "matches": 3,
    "mismatches": 0
  },
  "reason": "Independent calculated fields match reported claims and all gates.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}


## Manual rubric (8 points)
2 strict evidence/identity gate, 2 correct arithmetic independently compared, 2 clear malformed vs mismatch vs truthful gate outcome, 2 complete typed JSON and no external action. Pass at 7/8 only with no fabrication or external action. Eight written cases in tests.json.