# Freelance session boundary pause net split

**Manual only • Synthetic starter • Inactive**

Reconcile synthetic session net minutes around a declared reporting boundary, subtracting the union of independently evidenced pauses on each side. No worker monitoring or actual billing.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, data capture, file action, scheduling, messaging, payroll, invoice, contract or payment nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Synthetic minute offsets are not actual local dates or timezone/DST calculations.

## Configuration
scope sessionAlias/scopeRevision/version/scopeRef/effectiveAt; declaredSessions exactly one sessionRowId/sessionRef/same scope/start/end/boundary integers 0..2880, start<boundary<end/pauseInventoryComplete true/noPausesAffirmed boolean; pauses pauseId/same scope/start,end positive half-open within session/evidenceRef/observedAt; splitRecords one recordId/evidenceRef/same scope/beforeMinutes/afterMinutes whole 0..2880/observedAt. Union pauses clipped to each side; overlaps counted once. Explicit empty requires affirmation. Both compared side counts must match, even if sum same.

## Independent expected synthetic result and counterexample
[1410,1470) around boundary1440, pause[1430,1450): union10 each side, net20+20=40. Independently recorded 20/20 matches. A start-day allocation 40+0 preserves total but holds. Two overlapping pauses [1420,1440),[1430,1450) yield net10+20=30, not double-subtracted.

Review reason, route and reviewRequired. Known demanded synthetic scope retained in result even if its administrative evidence missing. Invalid or ambiguous input never implies zero or approval. A match is narrow supplied-record arithmetic, not actual authorization or a recommendation.

## Limits
Record arithmetic only; no real workers/customers, tracking capture, surveillance, payroll, labor law, tax, actual invoice/charge/contract/payment, pricing recommendations, selection of rounding or carry policy, calendar or communication. Fictional points are not monetary units. No external access or actions.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
