# Revision Decision Crosswalk
B42-P2 | Crosswalk three current estimate identities against independent prior decision records; no approval inference.

## Setup
Copy system.txt and user.txt into a fresh chat. Replace placeholder with the complete fictional JSON envelope, not a real business export. Use example.input.json for a walkthrough. Read output.schema.json and compare each output field to example.output.json. No model execution or native import verified.

## Input contract
Input envelope: object with exact keys scope (nonblank string), version (nonblank string), unit (line), groupId (nonblank string), records (object with exact keys and nested row fields/types shown below), claims (object with exactly unchangedAccepted, changed, unmatched, nonaccepted). Counts and claims are integers unless the example contains an alias string; claim values may be signed for balances. Nested rows and arrays must match the stated cardinalities. Reject unexpected keys except entirely empty placeholder rows which are ignored; unsupported populated rows held separately. All optionality is explicit. The example is the concrete type/key reference:
{
  "scope": "R42-demo",
  "version": "R2",
  "unit": "line",
  "groupId": "GROUP1",
  "records": {
    "current": [
      {
        "id": "A",
        "fingerprint": "F1",
        "evidence": "E1",
        "scope": "R42-demo",
        "version": "R2",
        "unit": "line"
      },
      {
        "id": "B",
        "fingerprint": "F2-new",
        "evidence": "E2",
        "scope": "R42-demo",
        "version": "R2",
        "unit": "line"
      },
      {
        "id": "C",
        "fingerprint": "F3",
        "evidence": "E3",
        "scope": "R42-demo",
        "version": "R2",
        "unit": "line"
      }
    ],
    "prior": [
      {
        "id": "B",
        "fingerprint": "F2-old",
        "decision": "accepted",
        "evidence": "P2",
        "scope": "R42-demo",
        "version": "R1",
        "unit": "line"
      },
      {
        "id": "A",
        "fingerprint": "F1",
        "decision": "accepted",
        "evidence": "P1",
        "scope": "R42-demo",
        "version": "R1",
        "unit": "line"
      },
      {
        "id": "C",
        "fingerprint": "F3",
        "decision": "declined",
        "evidence": "P3",
        "scope": "R42-demo",
        "version": "R1",
        "unit": "line"
      }
    ],
    "priorVersion": "R1"
  },
  "claims": {
    "unchangedAccepted": 1,
    "changed": 1,
    "unmatched": 0,
    "nonaccepted": 1
  }
}

## Procedure
1. Validate exactly three unique current aliases and exactly three unique prior decision aliases, separately evidenced; all evidence distinct across sets. Fingerprints are literal nonblank tokens. Require explicit earlier version label distinct from current version; prior decisions accepted, declined or pending only.
2. Join by exact alias, not row position, with unmatched current keys counted independently. Categorize matched fingerprint differences as changed; otherwise accepted becomes unchangedAccepted, declined/pending becomes nonaccepted.
3. Compare all four cohort claims, whose sum must be 3. Report prior-only aliases separately in notes. Never infer a new approval: unchangedAccepted is prior evidence only.

## Evidence and safety contract
Synthetic record arithmetic only. No real identity, serial, password, diagnosis, repair procedure, compatibility, warranty, legal or financial interpretation, stock modification, messaging or external action. Integer quantities 0..1000000 unless positive explicitly required. No strings coerced to numbers, booleans, fractional or negative input counts. Alias/evidence IDs are literal nonblank strings (case-sensitive), no wildcard or guessed matching. All records belong to exactly the supplied scope R42-demo, current revision R2 and declared unit for the example; replace with other fictional values only if the entire record set has coherent scope/version/unit. For the crosswalk only, prior rows belong to separately declared priorVersion; the priorVersion must not equal current revision. Every nested row carries scope, version, unit explicitly. Reject missing/duplicate administrative IDs, evidence, stale version/unit/scope, invalid constraints or contradictory observations; keep known required group in denominator as held, return null for every derived field. Empty object alone is not a record; populated unknown extra record is held unclassified; never silently use as zero. If the group ID or scope is absent, output literal UNKNOWN for the absent identity and hold; do not fabricate an alias. Root-level context and evidence inherit the explicit envelope; row-level evidence uses the nested scope/version/unit. Missing claims or malformed claim types hold all arithmetic null. If valid inputs and correctly typed claims but numerically/textually incorrect, status mismatch with independently derived fields retained. If valid arithmetic violates a stated gate, hold with derived values and concrete reason. No fabricated evidence.

## Independently authored expected example
- unchangedAccepted: 1
- changed: 1
- unmatched: 0
- nonaccepted: 1

## Manual rubric (8 points)
2 for complete strict identity/evidence gate; 2 for exact arithmetic and claims compared independently; 2 for distinct invalid/mismatch/held outcome and null handling; 2 for correctly typed complete output and no external action. Pass at 7/8 only if no fabricated evidence or unsafe action. Review tests.json, 8 written cases (not model executed).
