# Fixed vs Minimal Signature Padding
Compare independent fixed and minimum four-page tail conventions.

## Import guide
Import data.csv as a new database. Set Row ID as Title, Record Type and Review status as Select; Scope, Version, Unit and Source JSON as Text. Attach cover.svg as an original illustration (render separately if SVG unsupported). Native import not verified. These are source-record rows for manual audit, not a live formula system. Group by Record Type and filter review/held. Preserve independent evidence aliases, never replace observations with derived calculations. Use Source JSON grouped by type to reproduce prompt input records.

1. Require P positive integer, S multiple of four between 4 and 64, exactly two distinct convention observations minimal/fixed.
2. q=floor(P/S), r=P mod S, sig=q+indicator(r>0). Minimal tail is ceil(r/4)×4, including zero; fixed tail is S only if r>0.
3. Compute minimal pages=qS+minimalTail and fixed pages=qS+fixedTail; blank=pages−P and sheets=pages/4 for each. Compare all nine independent claims.

## Evidence and scope
Synthetic abstract ordinal/count arithmetic only. No actual PDF, book content, copyrighted excerpts, printing, printer configuration, production procedure or external action. Input integers 0..1000000 unless stricter bounds or positivity specified. No coercing strings, booleans or fractional values. Identity/evidence aliases literal nonblank case-sensitive fictional tokens; no wildcard. All nested rows carry exact matching scope, version and unit; unique observation IDs (also distinct from groupId) and unique evidence IDs across all rows; evidence and identity aliases never reused across roles. Missing administrative ID retains known group as held; use literal UNKNOWN for absent scope/group ID. Root fields inherit envelope. Ignore entirely empty placeholder row; populated unknown extra record held unclassified separately. Missing/malformed claims or observations, duplicate IDs/evidence, wrong version/scope/unit, invalid constraint, missing explicit BLANK hold all derived fields null. Correctly typed but false claims mismatch with independent derived fields retained. Valid arithmetic with truthful shortage is hold with derived diagnostics. pageCountEvidence is an independently required literal evidence alias; signatureSizeEvidence is an independently required literal evidence alias. Root group ID and nested observation IDs distinct; all evidence IDs unique including context. Identity and evidence aliases never reused across roles. No inferred evidence; no external action.

## Expected example
{
  "scope": "B43-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "full": 2,
    "remainder": 5,
    "signatures": 3,
    "minimalPages": 40,
    "minimalBlank": 3,
    "minimalSheets": 10,
    "fixedPages": 48,
    "fixedBlank": 11,
    "fixedSheets": 12
  },
  "reason": "Independent calculated fields match reported claims and all gates.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}


Adversarial example: Nonmultiple | S=10 | hold null. Compare each claim, mark Verified/Held/Mismatch manually. Clear example rows before another fictional exercise.
