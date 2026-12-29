# Revision Decision Crosswalk
Crosswalk three current estimate identities against independent prior decision records; no approval inference.

## Import guide
Import data.csv as a new database. Set Row ID as Title, Record Type and Review status as Select; Scope, Version, Unit and Source JSON as Text. Attach cover.svg as an original illustration (render separately if SVG is unsupported). No native import tested. These are source-record rows; use a manual review, not an implied Notion formula. Group view by Record Type; filter Review status Review or Held. Preserve every independent evidence alias; never replace original observations with calculated claims. Copy the source JSON values into the prompt input structure using the row types; the CSV revision for prior rows is independent. Mark review status Verified, Held or Mismatch manually after checking.

1. Validate exactly three unique current aliases and exactly three unique prior decision aliases, separately evidenced; all evidence distinct across sets. Fingerprints are literal nonblank tokens. Require explicit earlier version label distinct from current version; prior decisions accepted, declined or pending only.
2. Join by exact alias, not row position, with unmatched current keys counted independently. Categorize matched fingerprint differences as changed; otherwise accepted becomes unchangedAccepted, declined/pending becomes nonaccepted.
3. Compare all four cohort claims, whose sum must be 3. Report prior-only aliases separately in notes. Never infer a new approval: unchangedAccepted is prior evidence only.

## Review gates
Synthetic record arithmetic only. No real identity, serial, password, diagnosis, repair procedure, compatibility, warranty, legal or financial interpretation, stock modification, messaging or external action. Integer quantities 0..1000000 unless positive explicitly required. No strings coerced to numbers, booleans, fractional or negative input counts. Alias/evidence IDs are literal nonblank strings (case-sensitive), no wildcard or guessed matching. All records belong to exactly the supplied scope R42-demo, current revision R2 and declared unit for the example; replace with other fictional values only if the entire record set has coherent scope/version/unit. For the crosswalk only, prior rows belong to separately declared priorVersion; the priorVersion must not equal current revision. Every nested row carries scope, version, unit explicitly. Reject missing/duplicate administrative IDs, evidence, stale version/unit/scope, invalid constraints or contradictory observations; keep known required group in denominator as held, return null for every derived field. Empty object alone is not a record; populated unknown extra record is held unclassified; never silently use as zero. If the group ID or scope is absent, output literal UNKNOWN for the absent identity and hold; do not fabricate an alias. Root-level context and evidence inherit the explicit envelope; row-level evidence uses the nested scope/version/unit. Missing claims or malformed claim types hold all arithmetic null. If valid inputs and correctly typed claims but numerically/textually incorrect, status mismatch with independently derived fields retained. If valid arithmetic violates a stated gate, hold with derived values and concrete reason. No fabricated evidence.

## Example expected values
{
  "unchangedAccepted": 1,
  "changed": 1,
  "unmatched": 0,
  "nonaccepted": 1
}


Counterexample: Permutation | Swap prior row positions | same 1,1,0,1 verified. Clear synthetic records before making another fictional example. Not a real repair workflow, approval or stock system.
