# Complete Set Yield Record
Reconcile three fictional signature cohorts without pooling them.

## Import guide
Import data.csv as a new database. Set Row ID as Title, Record Type and Review status as Select; Scope, Version, Unit and Source JSON as Text. Attach cover.svg as an original illustration (render separately if SVG unsupported). Native import not verified. These are source-record rows for manual audit, not a live formula system. Group by Record Type and filter review/held. Preserve independent evidence aliases, never replace observations with derived calculations. Use Source JSON grouped by type to reproduce prompt input records.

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


Adversarial example: Excess held | B held=6 | hold null. Compare each claim, mark Verified/Held/Mismatch manually. Clear example rows before another fictional exercise.
