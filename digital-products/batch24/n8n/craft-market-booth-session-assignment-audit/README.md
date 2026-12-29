# Craft market booth session assignment audit

**Manual only • Synthetic starter • Inactive**

Compare synthetic booth-session slot and coded exhibitor assignment evidence; no venue plan, crowd safety or actual assignment.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file action, order, scheduling, messaging or payment nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers are exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Observation time must be within these inclusive bounds. No inferred timezone or locale.

## Configuration
scope eventAlias/layoutRevision/version/scopeRef/effectiveAt; expectedSlots sessionAlias/slotAlias/slotRowId/vendorAlias/capacity exact integer 1/same scope/requirementRef; assignmentRecords sessionAlias/slotAlias/vendorAlias/recordId/same scope/state assigned/unassigned/withdrawn/evidenceRef/observedAt. Unique slot per session and exclusive vendor per session; same slot/vendor different session permitted. Explicit unassigned/withdrawn retained; no map or assignment action.

## Independent expected synthetic result
SESSION-A SLOT-1 exact, SLOT-2 withdrawn; SESSION-B SLOT-1 same vendor permitted exact, SLOT-2 missing admin held, SLOT-3 missing. 2/5 matched=40%.

Review results, reason, unclassified records, and reviewRequired. Known logical keys remain in the denominator when administrative ID missing; unknown required identities make coverage undefined. Unclassified records separate from valid assessed values. A match is narrow supplied-record evidence, not independent authenticity or real-world approval. No external actions.

## Limits
Metadata-only; no real addresses, vendor/patron identifiers, accounts, credentials, artwork, book text, actual purchase, lending or renewal, construction/wiring/installation, risk or safety advice, material or financial recommendation, tax advice, crowd/site plan, fines, lending policy, external contact or actual sales/payment activity.

## Verification
Offline tests included in parent test-workflows.cjs. Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
