# Four Position Sheet Record
Audit abstract LTR four-position ordinal claims.

## Import guide
Import data.csv as a new database. Set Row ID as Title, Record Type and Review status as Select; Scope, Version, Unit and Source JSON as Text. Attach cover.svg as an original illustration (render separately if SVG unsupported). Native import not verified. These are source-record rows for manual audit, not a live formula system. Group by Record Type and filter review/held. Preserve independent evidence aliases, never replace observations with derived calculations. Use Source JSON grouped by type to reproduce prompt input records.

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


Adversarial example: Swap | Swap observed FL and FR values, claim mismatches=2 | mismatch, expected 26/19/20/25. Compare each claim, mark Verified/Held/Mismatch manually. Clear example rows before another fictional exercise.
