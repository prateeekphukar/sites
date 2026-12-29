# Archive accession range disposition coverage

**Manual only • Synthetic starter • Inactive**

Expand supplied synthetic inclusive register intervals into each declared number and audit exactly-one disposition evidence. No actual accession, allocation or archive action.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, data access, file action, search, scheduling, messaging, allocation or renumbering nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers are exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Observation time must be within these inclusive bounds. No inferred timezone or locale.

## Configuration
scope registerAlias/registerRevision/version/scopeRef/effectiveAt/rangeStart/rangeEnd positive 1..50 inclusive; intervalRecords recordId/evidenceRef/same scope/startNumber/endNumber within required range/state issued/reserved/voided/observedAt. Unique records and evidence; invalid/outside/stale ignored for coverage but held separately. For every number coveringCount exact; exactly one valid interval determines state; gap zero, overlap >1 even same state, union count separate.

## Independent expected synthetic result and counterexample
1–3 issued and 3–5 voided: union covers 5, exactly-one coverage4, overlap1 at number3, gap0, completeDisposition false. Unlike record-level validation, both individually valid intervals conflict at interior 3. Alternative 1–2 and 4–5 gives gap3.

Review results, reason, unclassified records, and reviewRequired. Known logical keys remain in the denominator when administrative ID missing; unknown required identities make coverage undefined. Unclassified records separate from valid assessed values. A match is narrow supplied-record evidence, not independent authenticity or a proof of a person's identity/truth. No external actions.

## Limits
Metadata-only; no actual archive access, records, person data, titles, ownership, ancestry/kinship/DNA, conservation/handling, retention, identity inference, legal status, real accession allocation, search or renumbering, external communication or action. Never infer absence, authenticity, truth or independent source ancestry from these records.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule counterexamples (not claimed to be verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
