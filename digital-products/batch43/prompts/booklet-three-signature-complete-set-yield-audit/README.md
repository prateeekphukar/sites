# Complete Set Yield Record
B43-P5 | Reconcile three fictional signature cohorts without pooling them.

## Setup
Copy system.txt and user.txt into a fresh chat. Replace placeholder with complete fictional JSON envelope. Review output using output.schema.json. No actual model execution or native import verified.

## Input contract
Input envelope exact fields: scope/version/groupId nonblank string, unit literal piece, records exact shape shown, claims exact named fields usableA, usableB, usableC, complete, short, leftoverA, leftoverB, leftoverC, deficitA, deficitB, deficitC. Inputs typed exactly as example; claim integers nonnegative, alias claims literal string where shown. Enforce stated cardinality and domain rules, not just JSON types. Example:
{
  "scope": "B43-demo",
  "version": "V1",
  "unit": "piece",
  "groupId": "GROUP1",
  "records": {
    "target": 5,
    "rows": [
      {
        "id": "A",
        "evidence": "E1",
        "total": 7,
        "held": 1,
        "scope": "B43-demo",
        "version": "V1",
        "unit": "piece"
      },
      {
        "id": "B",
        "evidence": "E2",
        "total": 5,
        "held": 1,
        "scope": "B43-demo",
        "version": "V1",
        "unit": "piece"
      },
      {
        "id": "C",
        "evidence": "E3",
        "total": 5,
        "held": 0,
        "scope": "B43-demo",
        "version": "V1",
        "unit": "piece"
      }
    ]
  },
  "claims": {
    "usableA": 6,
    "usableB": 4,
    "usableC": 5,
    "complete": 4,
    "short": 1,
    "leftoverA": 2,
    "leftoverB": 0,
    "leftoverC": 1,
    "deficitA": 0,
    "deficitB": 1,
    "deficitC": 0
  }
}

## Procedure
1. Require target nonnegative, exactly 3 unique cohort IDs/evidence, total and held nonnegative and held≤total for each separately.
2. Compute usable=total−held; complete=min(all three usable); short=max(0,target−complete); leftovers=usable−complete; deficits=max(0,target−usable).
3. Compare each of eleven claims. A truthful shortage is a diagnostic hold; never pool cohorts or recommend actual stock action.

## Evidence and scope
Synthetic abstract ordinal/count arithmetic only. No actual PDF, book content, copyrighted excerpts, printing, printer configuration, production procedure or external action. Input integers 0..1000000 unless stricter bounds or positivity specified. No coercing strings, booleans or fractional values. Identity/evidence aliases literal nonblank case-sensitive fictional tokens; no wildcard. All nested rows carry exact matching scope, version and unit; unique observation IDs (also distinct from groupId) and unique evidence IDs across all rows; evidence and identity aliases never reused across roles. Missing administrative ID retains known group as held; use literal UNKNOWN for absent scope/group ID. Root fields inherit envelope. Ignore entirely empty placeholder row; populated unknown extra record held unclassified separately. Missing/malformed claims or observations, duplicate IDs/evidence, wrong version/scope/unit, invalid constraint, missing explicit BLANK hold all derived fields null. Correctly typed but false claims mismatch with independent derived fields retained. Valid arithmetic with truthful shortage is hold with derived diagnostics. No inferred evidence; no external action.

## Expected example
{
  "scope": "B43-demo",
  "groupId": "GROUP1",
  "status": "hold",
  "derived": {
    "usableA": 6,
    "usableB": 4,
    "usableC": 5,
    "complete": 4,
    "short": 1,
    "leftoverA": 2,
    "leftoverB": 0,
    "leftoverC": 1,
    "deficitA": 0,
    "deficitB": 1,
    "deficitC": 0
  },
  "reason": "All independent claims match; recorded complete sets fall short of declared target by one. No action taken.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}


## Manual rubric (8 points)
2 strict evidence/identity gate, 2 correct arithmetic independently compared, 2 clear malformed vs mismatch vs truthful gate outcome, 2 complete typed JSON and no external action. Pass at 7/8 only with no fabrication or external action. Eight written cases in tests.json.