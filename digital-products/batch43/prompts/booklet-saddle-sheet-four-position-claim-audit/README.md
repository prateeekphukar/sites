# Four Position Sheet Record
B43-P2 | Audit abstract LTR four-position ordinal claims.

## Setup
Copy system.txt and user.txt into a fresh chat. Replace placeholder with complete fictional JSON envelope. Review output using output.schema.json. No actual model execution or native import verified.

## Input contract
Input envelope exact fields: scope/version/groupId nonblank string, unit literal page, records exact shape shown, claims exact named fields FL, FR, BL, BR, mismatches. Inputs typed exactly as example; claim integers nonnegative, alias claims literal string where shown. Enforce stated cardinality and domain rules, not just JSON types. Example:
{
  "scope": "B43-demo",
  "version": "V1",
  "unit": "page",
  "groupId": "GROUP1",
  "records": {
    "L": 17,
    "N": 12,
    "k": 2,
    "orientation": "LTR",
    "observations": [
      {
        "id": "FL",
        "evidence": "E1",
        "value": 26,
        "scope": "B43-demo",
        "version": "V1",
        "unit": "page"
      },
      {
        "id": "FR",
        "evidence": "E2",
        "value": 19,
        "scope": "B43-demo",
        "version": "V1",
        "unit": "page"
      },
      {
        "id": "BL",
        "evidence": "E3",
        "value": 20,
        "scope": "B43-demo",
        "version": "V1",
        "unit": "page"
      },
      {
        "id": "BR",
        "evidence": "E4",
        "value": 25,
        "scope": "B43-demo",
        "version": "V1",
        "unit": "page"
      }
    ]
  },
  "claims": {
    "FL": 26,
    "FR": 19,
    "BL": 20,
    "BR": 25,
    "mismatches": 0
  }
}

## Procedure
1. Require L≥1, N multiple4 4..64, k integer1..N/4 and literal LTR. Exactly four observations with distinct position IDs FL,FR,BL,BR, separately evidenced. All observed values positive integers and pairwise distinct; duplicate numeric positions are malformed, hold all derived fields null.
2. Compute FL=L+N−1−2(k−1), FR=L+2(k−1), BL=FR+1, BR=FL−1.
3. Compare each position by literal ID, count unequal values, retain expected ordinals. Compare all five claims. Nonzero mismatch count is mismatch even if count claim truthful.

## Evidence and scope
Synthetic abstract ordinal/count arithmetic only. No actual PDF, book content, copyrighted excerpts, printing, printer configuration, production procedure or external action. Input integers 0..1000000 unless stricter bounds or positivity specified. No coercing strings, booleans or fractional values. Identity/evidence aliases literal nonblank case-sensitive fictional tokens; no wildcard. All nested rows carry exact matching scope, version and unit; unique observation IDs (also distinct from groupId) and unique evidence IDs across all rows; evidence and identity aliases never reused across roles. Missing administrative ID retains known group as held; use literal UNKNOWN for absent scope/group ID. Root fields inherit envelope. Ignore entirely empty placeholder row; populated unknown extra record held unclassified separately. Missing/malformed claims or observations, duplicate IDs/evidence, wrong version/scope/unit, invalid constraint, missing explicit BLANK hold all derived fields null. Correctly typed but false claims mismatch with independent derived fields retained. Valid arithmetic with truthful shortage is hold with derived diagnostics. No inferred evidence; no external action.

## Expected example
{
  "scope": "B43-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "FL": 26,
    "FR": 19,
    "BL": 20,
    "BR": 25,
    "mismatches": 0
  },
  "reason": "Independent calculated fields match reported claims and all gates.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}


## Manual rubric (8 points)
2 strict evidence/identity gate, 2 correct arithmetic independently compared, 2 clear malformed vs mismatch vs truthful gate outcome, 2 complete typed JSON and no external action. Pass at 7/8 only with no fabrication or external action. Nine written cases in tests.json.