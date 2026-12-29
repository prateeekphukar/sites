# Visible Folio Prefix Record
B43-P6 | Compare explicit visible-number flags against independently observed labels.

## Setup
Copy system.txt and user.txt into a fresh chat. Replace placeholder with complete fictional JSON envelope. Review output using output.schema.json. No actual model execution or native import verified.

## Input contract
Input envelope exact fields: scope/version/groupId nonblank string, unit literal folio, records exact shape shown, claims exact named fields numbered, next, mismatches, expectedP1, expectedP2, expectedP3, expectedP4, expectedP5, expectedP6. Inputs typed exactly as example; claim integers nonnegative, alias claims literal string where shown. Enforce stated cardinality and domain rules, not just JSON types. Example:
{
  "scope": "B43-demo",
  "version": "V1",
  "unit": "folio",
  "groupId": "GROUP1",
  "records": {
    "start": 7,
    "rows": [
      {
        "id": "P1",
        "evidence": "E1",
        "flag": 1,
        "observed": 7,
        "scope": "B43-demo",
        "version": "V1",
        "unit": "folio"
      },
      {
        "id": "P2",
        "evidence": "E2",
        "flag": 0,
        "observed": "BLANK",
        "scope": "B43-demo",
        "version": "V1",
        "unit": "folio"
      },
      {
        "id": "P3",
        "evidence": "E3",
        "flag": 1,
        "observed": 8,
        "scope": "B43-demo",
        "version": "V1",
        "unit": "folio"
      },
      {
        "id": "P4",
        "evidence": "E4",
        "flag": 1,
        "observed": 9,
        "scope": "B43-demo",
        "version": "V1",
        "unit": "folio"
      },
      {
        "id": "P5",
        "evidence": "E5",
        "flag": 0,
        "observed": "BLANK",
        "scope": "B43-demo",
        "version": "V1",
        "unit": "folio"
      },
      {
        "id": "P6",
        "evidence": "E6",
        "flag": 1,
        "observed": 10,
        "scope": "B43-demo",
        "version": "V1",
        "unit": "folio"
      }
    ]
  },
  "claims": {
    "numbered": 4,
    "next": 11,
    "mismatches": 0,
    "expectedP1": 7,
    "expectedP2": "BLANK",
    "expectedP3": 8,
    "expectedP4": 9,
    "expectedP5": "BLANK",
    "expectedP6": 10
  }
}

## Procedure
1. Require positive start, exactly six unique ordered position/evidence IDs and flags integer 0 or 1. Observed must be explicit positive integer or literal BLANK; missing is invalid.
2. Initialize ordinal=start. At flag1 expect current ordinal then increment; at flag0 expect BLANK and do not increment. Compare expected label at each position, no coercion.
3. Return numbered=sum flags, next=start+numbered, mismatch count of exact observations, AND expectedP1 through expectedP6, each positive integer or literal BLANK in position order. Compare each label claim independently; incorrect label claim does not change observation mismatch count. Null all nine derived fields on malformed records. Compare all claims. Nonzero mismatches is mismatch even if count claim truthful.

## Evidence and scope
Synthetic abstract ordinal/count arithmetic only. No actual PDF, book content, copyrighted excerpts, printing, printer configuration, production procedure or external action. Input integers 0..1000000 unless stricter bounds or positivity specified. No coercing strings, booleans or fractional values. Identity/evidence aliases literal nonblank case-sensitive fictional tokens; no wildcard. All nested rows carry exact matching scope, version and unit; unique observation IDs (also distinct from groupId) and unique evidence IDs across all rows; evidence and identity aliases never reused across roles. Missing administrative ID retains known group as held; use literal UNKNOWN for absent scope/group ID. Root fields inherit envelope. Ignore entirely empty placeholder row; populated unknown extra record held unclassified separately. Missing/malformed claims or observations, duplicate IDs/evidence, wrong version/scope/unit, invalid constraint, missing explicit BLANK hold all derived fields null. Correctly typed but false claims mismatch with independent derived fields retained. Valid arithmetic with truthful shortage is hold with derived diagnostics. No inferred evidence; no external action.

## Expected example
{
  "scope": "B43-demo",
  "groupId": "GROUP1",
  "status": "verified",
  "derived": {
    "numbered": 4,
    "next": 11,
    "mismatches": 0,
    "expectedP1": 7,
    "expectedP2": "BLANK",
    "expectedP3": 8,
    "expectedP4": 9,
    "expectedP5": "BLANK",
    "expectedP6": 10
  },
  "reason": "Independent calculated fields match reported claims and all gates.",
  "unclassified": 0,
  "logicalRequiredGroups": 1,
  "external_action_taken": false
}


## Manual rubric (8 points)
2 strict evidence/identity gate, 2 correct arithmetic independently compared, 2 clear malformed vs mismatch vs truthful gate outcome, 2 complete typed JSON and no external action. Pass at 7/8 only with no fabrication or external action. Nine written cases in tests.json.