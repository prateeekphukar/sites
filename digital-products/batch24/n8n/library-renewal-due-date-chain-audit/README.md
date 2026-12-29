# Library renewal due date chain audit

**Manual only • Synthetic starter • Inactive**

Reconcile synthetic chronological renewal attempt records to declared opening and reported final due dates; no actual renewal, policy, fines, reminders or advice.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file action, order, scheduling, messaging or payment nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers are exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Observation time must be within these inclusive bounds. No inferred timezone or locale.

## Configuration
scope libraryAlias/copyAlias/loanAlias/loanRevision/localCalendarAlias/version/scopeRef/effectiveAt/openingDueDate/reportedFinalDueDate local YYYY-MM-DD/chainComplete boolean/noRenewalsAffirmed boolean; expectedAttempts attemptKey/ordinal unique 1..N/attemptRowId/same scope/requirementRef; attemptRecords attemptKey/ordinal/recordId/same scope/state approved/denied/pending/priorDueDate/newDueDate strictly later if approved, null otherwise/evidenceRef/observedAt. Strict chronological recorded timestamps, prior due date must equal previous computed effective date. Denied/pending preserve due. Full chain and no unknown evidence only; empty requires explicit no-renewal affirmation. Difference local calendar days calculated minus reported.

## Independent expected synthetic result
A approved to Feb10; B denied preserves Feb10; C approved to Feb15. Reported final Feb15 exact, difference0. No external renewal.

Review results, reason, unclassified records, and reviewRequired. Known logical keys remain in the denominator when administrative ID missing; unknown required identities make coverage undefined. Unclassified records separate from valid assessed values. A match is narrow supplied-record evidence, not independent authenticity or real-world approval. No external actions.

## Limits
Metadata-only; no real addresses, vendor/patron identifiers, accounts, credentials, artwork, book text, actual purchase, lending or renewal, construction/wiring/installation, risk or safety advice, material or financial recommendation, tax advice, crowd/site plan, fines, lending policy, external contact or actual sales/payment activity.

## Verification
Offline tests included in parent test-workflows.cjs. Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
