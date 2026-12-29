# Genealogy search year window union coverage

**Manual only • Synthetic starter • Inactive**

Expand supplied fictional search attempts into requested distinct calendar years by exact query variant; no actual archive search, identity inference or absence claim.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, data access, file action, search, scheduling, messaging, allocation or renumbering nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers are exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Observation time must be within these inclusive bounds. No inferred timezone or locale.

## Configuration
scope questionAlias/collectionAlias/queryVariant/version/scopeRef/effectiveAt/startYear/endYear inclusive 1800..2100 span≤50; searchAttempts attemptId/receiptAlias unique/same scope/startYear/endYear inclusive inside declared window/outcome FOUND/NO_RESULT/INACCESSIBLE/observedAt. Completed FOUND/NO_RESULT count for union; inaccessible does not. Overlap counted once, inaccessible-only vs no valid attempt distinct. Invalid/outside/stale/mixed variant held separately and not counted.

## Independent expected synthetic result and counterexample
1800–1802 FOUND, 1802–1803 NO_RESULT cover 4 distinct years; 1804 inaccessible-only gap1; coverage80%. Every attempt has receipt, yet requested years not fully covered.

Review results, reason, unclassified records, and reviewRequired. Known logical keys remain in the denominator when administrative ID missing; unknown required identities make coverage undefined. Unclassified records separate from valid assessed values. A match is narrow supplied-record evidence, not independent authenticity or a proof of a person's identity/truth. No external actions.

## Limits
Metadata-only; no actual archive access, records, person data, titles, ownership, ancestry/kinship/DNA, conservation/handling, retention, identity inference, legal status, real accession allocation, search or renumbering, external communication or action. Never infer absence, authenticity, truth or independent source ancestry from these records.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule counterexamples (not claimed to be verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
