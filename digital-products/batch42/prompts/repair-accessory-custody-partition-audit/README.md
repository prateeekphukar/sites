# Accessory Custody Partition
B42-P1 | Review three independently identified accessory records, without offsetting excess across aliases.

## Setup
Copy system.txt and user.txt into a fresh chat. Replace placeholder with the complete fictional JSON envelope, not a real business export. Use example.input.json for a walkthrough. Read output.schema.json and compare each output field to example.output.json. No model execution or native import verified.

## Input contract
Input envelope: object with exact keys scope (nonblank string), version (nonblank string), unit (count), groupId (nonblank string), records (object with exact keys and nested row fields/types shown below), claims (object with exactly balanceA, balanceB, balanceC, totalIntake, totalOutstanding). Counts and claims are integers unless the example contains an alias string; claim values may be signed for balances. Nested rows and arrays must match the stated cardinalities. Reject unexpected keys except entirely empty placeholder rows which are ignored; unsupported populated rows held separately. All optionality is explicit. The example is the concrete type/key reference:
{
  "scope": "R42-demo",
  "version": "R2",
  "unit": "count",
  "groupId": "GROUP1",
  "records": {
    "rows": [
      {
        "id": "A",
        "evidence": "E1",
        "retentionEvidence": "D1",
        "intake": 5,
        "returned": 2,
        "retained": 1,
        "outstanding": 2,
        "scope": "R42-demo",
        "version": "R2",
        "unit": "count"
      },
      {
        "id": "B",
        "evidence": "E2",
        "retentionEvidence": "D2",
        "intake": 3,
        "returned": 3,
        "retained": 0,
        "outstanding": 0,
        "scope": "R42-demo",
        "version": "R2",
        "unit": "count"
      },
      {
        "id": "C",
        "evidence": "E3",
        "retentionEvidence": "D3",
        "intake": 4,
        "returned": 1,
        "retained": 2,
        "outstanding": 1,
        "scope": "R42-demo",
        "version": "R2",
        "unit": "count"
      }
    ]
  },
  "claims": {
    "balanceA": 0,
    "balanceB": 0,
    "balanceC": 0,
    "totalIntake": 12,
    "totalOutstanding": 3
  }
}

## Procedure
1. Require exactly three distinct accessory aliases and evidence IDs. Each row's positive retained count must have a distinct explicit retention evidence reference; zero retained is recorded explicitly.
2. Validate all four nonnegative counts per row and calculate balance=intake−returned−retained−outstanding separately, in A/B/C input order.
3. Sum intake and outstanding separately for diagnostics only. Hold any nonzero balance; do not net different accessory balances. Compare each claim independently.

## Evidence and safety contract
Synthetic record arithmetic only. No real identity, serial, password, diagnosis, repair procedure, compatibility, warranty, legal or financial interpretation, stock modification, messaging or external action. Integer quantities 0..1000000 unless positive explicitly required. No strings coerced to numbers, booleans, fractional or negative input counts. Alias/evidence IDs are literal nonblank strings (case-sensitive), no wildcard or guessed matching. All records belong to exactly the supplied scope R42-demo, current revision R2 and declared unit for the example; replace with other fictional values only if the entire record set has coherent scope/version/unit. For the crosswalk only, prior rows belong to separately declared priorVersion; the priorVersion must not equal current revision. Every nested row carries scope, version, unit explicitly. Reject missing/duplicate administrative IDs, evidence, stale version/unit/scope, invalid constraints or contradictory observations; keep known required group in denominator as held, return null for every derived field. Empty object alone is not a record; populated unknown extra record is held unclassified; never silently use as zero. If the group ID or scope is absent, output literal UNKNOWN for the absent identity and hold; do not fabricate an alias. Root-level context and evidence inherit the explicit envelope; row-level evidence uses the nested scope/version/unit. Missing claims or malformed claim types hold all arithmetic null. If valid inputs and correctly typed claims but numerically/textually incorrect, status mismatch with independently derived fields retained. If valid arithmetic violates a stated gate, hold with derived values and concrete reason. No fabricated evidence.

## Independently authored expected example
- balanceA: 0
- balanceB: 0
- balanceC: 0
- totalIntake: 12
- totalOutstanding: 3

## Manual rubric (8 points)
2 for complete strict identity/evidence gate; 2 for exact arithmetic and claims compared independently; 2 for distinct invalid/mismatch/held outcome and null handling; 2 for correctly typed complete output and no external action. Pass at 7/8 only if no fabricated evidence or unsafe action. Review tests.json, 8 written cases (not model executed).
