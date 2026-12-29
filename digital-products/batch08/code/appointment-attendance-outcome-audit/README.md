# Attendance Outcome Audit

**Use case:** Salon, tutoring and scheduled service operations. Group unique supplied records into completed, no-show, cancelled, future or ongoing, and unknown; total scheduled minutes.

## Run
From the code batch folder (Node.js 18+; no package installation):

`node run.mjs appointment-attendance-outcome-audit appointment-attendance-outcome-audit/sample.json`

Copy sample.json to an input file and edit its synthetic values. The module also exposes `run(input)` for programmatic use. CLI returns JSON and rejects malformed input with nonzero status. Expected sample output is in expected.json.

## Input
asOf ISO timestamp; appointments[] id, start, end, status completed/no-show/cancelled/unknown.

Times are ISO timestamps with Z or explicit numeric offset, no inferred timezone. IDs must be nonblank and unique where declared.

## Behavior
Cancellation is separated first, even future. Other records ending after asOf are future or ongoing regardless of stated outcome. Counts include completed and no-show; attendanceDenominator sums these two groups only. noShowRate is a ratio from 0 to 1 (noShowCount divided by attendanceDenominator), or null for a zero denominator; cancellations, future/ongoing, and unknown outcomes are excluded. Minutes round down, per appointment; not actual attended time.

## Review and limits
No network access, file modification, or external action by this utility. Does not confirm, book, send, contact, pay or establish entitlement. All examples synthetic. Human review required.

![Workflow diagram](diagram.svg)
