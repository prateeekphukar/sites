# Craft market stock carryback reconcile

**Manual only • Synthetic starter • Inactive**

Reconcile synthetic whole-unit carry-in/restock/disposition records against independently recorded carryback. No actual sales, payments, forecasts or tax advice.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file action, order, scheduling, messaging or payment nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers are exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Observation time must be within these inclusive bounds. No inferred timezone or locale.

## Configuration
scope eventAlias/eventRevision/version/scopeRef/effectiveAt; stockLines skuAlias/lineRowId/same scope/opening/restock/carryback nonnegative integers/balanceRef/eventLogComplete true/noDispositionsAffirmed boolean; dispositions skuAlias/dispositionId/same scope/kind sold/donated/damaged/other_non_return/quantity nonnegative whole/evidenceRef/observedAt. Opening + restock − recognized unique dispositions; excess or missing scope held. Empty records only affirmed; observed zero valid. No money or pricing.

## Independent expected synthetic result
SKU-A 10+5−10=5 exact; B 6−2=4 vs carryback5 difference−1; C explicit zero affirmed exact; D excess held; E no events without affirmation held.

Review results, reason, unclassified records, and reviewRequired. Known logical keys remain in the denominator when administrative ID missing; unknown required identities make coverage undefined. Unclassified records separate from valid assessed values. A match is narrow supplied-record evidence, not independent authenticity or real-world approval. No external actions.

## Limits
Metadata-only; no real addresses, vendor/patron identifiers, accounts, credentials, artwork, book text, actual purchase, lending or renewal, construction/wiring/installation, risk or safety advice, material or financial recommendation, tax advice, crowd/site plan, fines, lending policy, external contact or actual sales/payment activity.

## Verification
Offline tests included in parent test-workflows.cjs. Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
