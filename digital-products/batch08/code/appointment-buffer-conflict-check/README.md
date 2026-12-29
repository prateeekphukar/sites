# Appointment Buffer Conflict Check

**Use case:** Salons, workshops and resource scheduling. Expand appointments by setup and cleanup, compare shared provider or resource IDs and report overlapping time.

## Run
From the code batch folder (Node.js 18+; no package installation):

`node run.mjs appointment-buffer-conflict-check appointment-buffer-conflict-check/sample.json`

Copy sample.json to an input file and edit its synthetic values. The module also exposes `run(input)` for programmatic use. CLI returns JSON and rejects malformed input with nonzero status. Expected sample output is in expected.json.

## Input
appointments[] id/providerId/resourceIds/start/end/setupMinutes/cleanupMinutes. Minutes are nonnegative integers up to 1440.

Times are ISO timestamps with Z or explicit numeric offset, no inferred timezone. IDs must be nonblank and unique where declared.

## Behavior
Intervals are half-open, touching is not conflict. Distinguishes service-overlap from buffer-overlap; overlap seconds report expanded interval, not service-only overlap.

## Review and limits
No network access, file modification, or external action by this utility. Does not confirm, book, send, contact, pay or establish entitlement. All examples synthetic. Human review required.

![Workflow diagram](diagram.svg)
