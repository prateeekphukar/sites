# Freelance time export revision delta reconcile

**Manual only • Synthetic starter • Inactive**

Reconcile synthetic original exported minutes versus complete replacement revision and independently recorded signed change. No actual exports, invoices, payroll or adjustments.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, data capture, file action, scheduling, messaging, payroll, invoice, contract or payment nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Synthetic minute offsets are not actual local dates or timezone/DST calculations.

## Configuration
scope timeRecordAlias/projectAlias/scopeRevision/version/scopeRef/effectiveAt; revisionDeclarations exactly one declarationRowId/same scope/oldRevision distinct currentRevision/originalExportReceipt/originalMinutes whole0..2880/segmentInventoryComplete true/requiredSegmentCount/replacementState replacement or void/voidEvidenceId nonblank for void else null; replacementSegments segmentId/same scope/currentRevision/minutes0..2880/evidenceRef/observedAt; adjustmentRecords exactly one adjustmentId/same scope/oldRevision/currentRevision/signedMinutes whole −2880..2880/evidenceRef/observedAt. Replacement must one or more complete segments or explicit zero segments void with evidence. Total fits 0..2880. Signed delta replacement minus original, never original plus new.

## Independent expected synthetic result and counterexample
Original60, replacement20+35=55, signed delta−5; linked adjustment−5 matches. Linked +55 holds despite correct revision identifiers. Explicit no change zero valid; void replacement0 means −60.

Review reason, route and reviewRequired. Known demanded synthetic scope retained in result even if its administrative evidence missing. Invalid or ambiguous input never implies zero or approval. A match is narrow supplied-record arithmetic, not actual authorization or a recommendation.

## Limits
Record arithmetic only; no real workers/customers, tracking capture, surveillance, payroll, labor law, tax, actual invoice/charge/contract/payment, pricing recommendations, selection of rounding or carry policy, calendar or communication. Fictional points are not monetary units. No external access or actions.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
