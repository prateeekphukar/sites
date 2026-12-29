# Warranty Evidence Readiness

**Use case:** Home inventory and warranty organization. Compare supplied purchase and issue chronology, item IDs, optional serial and receipt reference.

## Run
From the code batch folder (Node.js 18+; no package installation):

`node run.mjs warranty-evidence-readiness warranty-evidence-readiness/sample.json`

Copy sample.json to an input file and edit its synthetic values. The module also exposes `run(input)` for programmatic use. CLI returns JSON and rejects malformed input with nonzero status. Expected sample output is in expected.json.

## Input
itemId, purchaseDate (nullable), issueDate, issueDescription, serial (optional), receipts[] with unique id, itemId, date, optional serial and reference.

## Behavior
Dates are ISO YYYY-MM-DD. A matching item/date/reference and, if supplied, serial are required for the reference-ready state. Unrelated receipts remain visible as separate IDs.

## Review and limits
An overlapping receipt ID or disagreeing dates/serial may indicate mixed paperwork; review these rather than infer entitlement. No network access, actual external actions, or file modification by the utility. All examples synthetic.

![Workflow diagram](diagram.svg)
