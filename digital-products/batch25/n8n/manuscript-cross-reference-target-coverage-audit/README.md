# Manuscript cross-reference target coverage audit

**Manual only • Synthetic starter • Inactive**

Review fictional occurrence-to-target aliases and independently supplied resolution records. No manuscript text, numbering inference or bibliographic advice.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file action, judging, scheduling, messaging, actual reveal or payment nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers are exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Observation time must be within these inclusive bounds. No inferred timezone or locale.

## Configuration
scope projectAlias/draftRevision/version/scopeRef/effectiveAt; expectedReferences occurrenceAlias/referenceRowId/same scope/expectedTargetAlias/expectedTargetType figure/table/section/requirementRef; targetInventory targetAlias/targetRowId/same scope/targetType/evidenceRef/observedAt; resolutionRecords occurrenceAlias/recordId/same scope/resolvedTargetAlias/resolvedTargetType/evidenceRef/observedAt. Target identity unique; many distinct occurrences can point to one valid target. Orphan, wrong type, duplicate/stale target or resolution held. Known required occurrence remains denominator if admin ID missing.

## Independent expected synthetic result
O-A and O-B both match same valid target; O-C mismatch held, O-D missing admin held, O-E orphan held, O-F missing. 2/6 matched=33.333…%.

Review results, reason, unclassified records, and reviewRequired. Known logical keys remain in the denominator when administrative ID missing; unknown required identities make coverage undefined. Unclassified records separate from valid assessed values. A match is narrow supplied-record evidence, not independent authenticity or real-world approval. No external actions.

## Limits
Metadata-only; no actual manuscript, titles, text, author/customer/presenter identities, copyrighted rubric or artwork, actual event judging/eligibility, submission, communication or publication, actual tasting/sample reveal, brew techniques, sensory recommendations, health/safety advice, standardized quality claims, payments or external access.

## Verification
Offline tests included in parent test-workflows.cjs. Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
