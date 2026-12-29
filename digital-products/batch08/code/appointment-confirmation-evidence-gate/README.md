# Confirmation Evidence Gate

**Use case:** Service teams reviewing reminder records. Check exactly one current slot/version confirmation reference, supplied allowed reminder channel, and future appointment.

## Run
From the code batch folder (Node.js 18+; no package installation):

`node run.mjs appointment-confirmation-evidence-gate appointment-confirmation-evidence-gate/sample.json`

Copy sample.json to an input file and edit its synthetic values. The module also exposes `run(input)` for programmatic use. CLI returns JSON and rejects malformed input with nonzero status. Expected sample output is in expected.json.

## Input
asOf/current object slotId/version/start/end/reminderChannel/allowedReminderChannels[]; confirmations[] unique id/slotId/version/status confirmed,declined,pending/reference/recordedAt.

Times are ISO timestamps with Z or explicit numeric offset, no inferred timezone. IDs must be nonblank and unique where declared.

## Behavior
Stale or unrelated evidence ignored. Future-dated current evidence, pending/declined or duplicate confirmation references hold. Channel list is supplied metadata, not consent verification.

## Review and limits
No network access, file modification, or external action by this utility. Does not confirm, book, send, contact, pay or establish entitlement. All examples synthetic. Human review required.

![Workflow diagram](diagram.svg)
