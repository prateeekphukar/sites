# Session Credit Reconcile

**Use case:** Tutoring, studio and prepaid service tracking. Calculate supplied allowance minus whole units from unique completed records; pending, voided and overage hold.

## Run
From the code batch folder (Node.js 18+; no package installation):

`node run.mjs service-session-credit-reconcile service-session-credit-reconcile/sample.json`

Copy sample.json to an input file and edit its synthetic values. The module also exposes `run(input)` for programmatic use. CLI returns JSON and rejects malformed input with nonzero status. Expected sample output is in expected.json.

## Input
packageId/allowance (integer ≥0); sessions[] unique id/packageId/units positive integer/status completed,pending,voided.

Times are ISO timestamps with Z or explicit numeric offset, no inferred timezone. IDs must be nonblank and unique where declared.

## Behavior
Pending/voided excluded from consumed units, but flagged. Negative balance is a recorded overage signal, never payment amount.

## Review and limits
No network access, file modification, or external action by this utility. Does not confirm, book, send, contact, pay or establish entitlement. All examples synthetic. Human review required.

![Workflow diagram](diagram.svg)
