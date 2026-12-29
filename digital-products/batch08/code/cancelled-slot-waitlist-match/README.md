# Cancelled Slot Waitlist Match

**Use case:** Small service teams managing waitlists. Review a future cancelled slot against current explicit opt-in, service, provider, duration, and availability windows.

## Run
From the code batch folder (Node.js 18+; no package installation):

`node run.mjs cancelled-slot-waitlist-match cancelled-slot-waitlist-match/sample.json`

Copy sample.json to an input file and edit its synthetic values. The module also exposes `run(input)` for programmatic use. CLI returns JSON and rejects malformed input with nonzero status. Expected sample output is in expected.json.

## Input
asOf; slot id/serviceId/providerId/start/end/cancelled; waitlist[] id/serviceId/providerIds/requestedAt/optIn/optInUntil/durationMinutes/windows[] start/end.

Times are ISO timestamps with Z or explicit numeric offset, no inferred timezone. IDs must be nonblank and unique where declared.

## Behavior
Considers proposed start fixed to slot start only. Current opt-in requires explicit true and expiry at or after both asOf and the proposed slot start; no inferred opt-in. Expiry before the slot excludes the candidate, even if opt-in is current now. This is a conservative local filtering rule, not verification of permission to contact. Qualifiers sorted by oldest request time then ID.

## Review and limits
No network access, file modification, or external action by this utility. Does not confirm, book, send, contact, pay or establish entitlement. All examples synthetic. Human review required.

![Workflow diagram](diagram.svg)
