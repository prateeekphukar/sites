# Fixed vs Minimal Signature Padding
B43-P1 | Compare independent fixed and minimum four-page tail conventions.

## Setup
Copy system.txt and user.txt into a fresh chat. Replace placeholder with complete fictional JSON envelope. Review output using output.schema.json. No actual model execution or native import verified.

## Input contract
Input envelope exact fields: scope/version/groupId nonblank string, unit literal page, records exact shape shown, claims exact named fields full, remainder, signatures, minimalPages, minimalBlank, minimalSheets, fixedPages, fixedBlank, fixedSheets. Inputs typed exactly as example; claim integers nonnegative, alias claims literal string where shown. Enforce stated cardinality and domain rules, not just JSON types. Example:
{
  "scope": "B43-demo",
  "version": "V1",
  "unit": "page",
  "groupId": "GROUP1",
  "records": {
    "pageCount": 37,
    "signatureSize": 16,
    "observations": [
      {
        "id": "O1",
        "evidence": "E1",
        "kind": "minimal",
        "scope": "B43-demo",
        "version": "V1",
        "unit": "page"
      },
      {
        "id": "O2",
        "evidence": "E2",
        "kind": "fixed",
        "scope": "B43-demo",
        "version": "V1",
        "unit": "page"
      }
    ],
    "pageCountEvidence": "CTX-P",
    "signatureSizeEvidence": "CTX-S"
  },
  "claims": {
    "full": 2,
    "remainder": 5,
    "signatures": 3,
    "minimalPages": 40,
    "minimalBlank": 3,
    "minimalSheets": 10,
    "fixedPages": 48,
    "fixedBlank": 11,
    "fixedSheets": 12
  }
}

## Procedure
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


## Manual rubric (8 points)
2 strict evidence/identity gate, 2 correct arithmetic independently compared, 2 clear malformed vs mismatch vs truthful gate outcome, 2 complete typed JSON and no external action. Pass at 7/8 only with no fabrication or external action. Nine written cases in tests.json.