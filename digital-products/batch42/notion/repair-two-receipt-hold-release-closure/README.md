# Two Receipt Release Closure
Reconcile recorded quantities against original order and separate receipt-level dispositions.

## Import guide
Import data.csv as a new database. Set Row ID as Title, Record Type and Review status as Select; Scope, Version, Unit and Source JSON as Text. Attach cover.svg as an original illustration (render separately if SVG is unsupported). No native import tested. These are source-record rows; use a manual review, not an implied Notion formula. Group view by Record Type; filter Review status Review or Held. Preserve every independent evidence alias; never replace original observations with calculated claims. Copy the source JSON values into the prompt input structure using the row types; the CSV revision for prior rows is independent. Mark review status Verified, Held or Mismatch manually after checking.

1. Require exactly two distinct receipts and independently unique receipt, release, order and cancellation evidence aliases; explicit zero cancel/release permitted with evidence. Validate all integer counts.
2. For each receipt require gross=accepted+held+rejected and release≤held. Require cancel+sum gross≤order. Never offset over-release against another receipt.
3. Compute outstanding=order−gross1−gross2−cancel, acceptedPlusReleased=sum accepted+release, remainingHeld=sum held−release, rejected=sum rejected. Check four claims plus total conservation.

## Review gates
Synthetic record arithmetic only. No real identity, serial, password, diagnosis, repair procedure, compatibility, warranty, legal or financial interpretation, stock modification, messaging or external action. Integer quantities 0..1000000 unless positive explicitly required. No strings coerced to numbers, booleans, fractional or negative input counts. Alias/evidence IDs are literal nonblank strings (case-sensitive), no wildcard or guessed matching. All records belong to exactly the supplied scope R42-demo, current revision R2 and declared unit for the example; replace with other fictional values only if the entire record set has coherent scope/version/unit. For the crosswalk only, prior rows belong to separately declared priorVersion; the priorVersion must not equal current revision. Every nested row carries scope, version, unit explicitly. Reject missing/duplicate administrative IDs, evidence, stale version/unit/scope, invalid constraints or contradictory observations; keep known required group in denominator as held, return null for every derived field. Empty object alone is not a record; populated unknown extra record is held unclassified; never silently use as zero. If the group ID or scope is absent, output literal UNKNOWN for the absent identity and hold; do not fabricate an alias. Root-level context and evidence inherit the explicit envelope; row-level evidence uses the nested scope/version/unit. Missing claims or malformed claim types hold all arithmetic null. If valid inputs and correctly typed claims but numerically/textually incorrect, status mismatch with independently derived fields retained. If valid arithmetic violates a stated gate, hold with derived values and concrete reason. No fabricated evidence.

## Example expected values
{
  "outstanding": 3,
  "acceptedPlusReleased": 11,
  "remainingHeld": 2,
  "rejected": 2
}


Counterexample: Net release deception | R1 release=3 R2 release=0 | hold null; R1 exceeds held. Clear synthetic records before making another fictional example. Not a real repair workflow, approval or stock system.
