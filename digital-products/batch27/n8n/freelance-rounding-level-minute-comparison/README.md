# Freelance rounding level minute comparison

**Manual only • Synthetic starter • Inactive**

Compare two explicit arithmetic rounding levels over a complete fictional minute list. No recommendations, actual price or assumed billing policy.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, data capture, file action, scheduling, messaging, payroll, invoice, contract or payment nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Synthetic minute offsets are not actual local dates or timezone/DST calculations.

## Configuration
scope groupAlias/dayAlias/policyAlias/scopeRevision/version/scopeRef/effectiveAt; declaredPolicies exactly one policyRowId/policyRef/same scope/increment integer1..60/inventoryComplete true/requiredSessionCount integer/noSessionsAffirmed boolean; sessions sessionId/same scope/minutes whole 0..2880/evidenceRef/observedAt; roundingRecords zero or one recordId/evidenceRef/same scope/approach per_session or pooled/minutes0..2880/observedAt. Compute exact sum, ceiling each independently then sum, ceiling pooled sum, signed per-session minus pooled delta. Exact and derived group totals must fit 0..2880; overflow held. No record is explicitly unrecorded, no inferred rule.

## Independent expected synthetic result and counterexample
Two 7-minute records, increment15: exact14, per-session30, pooled15, difference15; independent pooled15 matched. Same rounded quantity30 with stated pooled policy holds. Explicit zero durations round to zero.

Review reason, route and reviewRequired. Known demanded synthetic scope retained in result even if its administrative evidence missing. Invalid or ambiguous input never implies zero or approval. A match is narrow supplied-record arithmetic, not actual authorization or a recommendation.

## Limits
Record arithmetic only; no real workers/customers, tracking capture, surveillance, payroll, labor law, tax, actual invoice/charge/contract/payment, pricing recommendations, selection of rounding or carry policy, calendar or communication. Fictional points are not monetary units. No external access or actions.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
