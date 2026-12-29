# Reschedule State Reconcile

**Use case:** Appointment coordinators managing changed slots. Check a contiguous supplied booking version chain rooted at 1 with each replacement pointing to prior exact slot ID and exactly one active current record.

## Run
From the code batch folder (Node.js 18+; no package installation):

`node run.mjs appointment-reschedule-state-reconcile appointment-reschedule-state-reconcile/sample.json`

Copy sample.json to an input file and edit its synthetic values. The module also exposes `run(input)` for programmatic use. CLI returns JSON and rejects malformed input with nonzero status. Expected sample output is in expected.json.

## Input
bookingId/currentVersion positive integer; slots[] unique id/bookingId/version/replacesId (null at first version)/status active,superseded,pending,cancelled/start/end.

Times are ISO timestamps with Z or explicit numeric offset, no inferred timezone. IDs must be nonblank and unique where declared.

## Behavior
Holds pending, missing, duplicate version, future version, stale active or not superseded prior record. Unrelated IDs reported. No guessed replacement.

## Review and limits
No network access, file modification, or external action by this utility. Does not confirm, book, send, contact, pay or establish entitlement. All examples synthetic. Human review required.

![Workflow diagram](diagram.svg)
