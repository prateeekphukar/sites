# Practice rubric criterion record coverage

**Manual only • Synthetic starter • Inactive**

Arithmetic evidence check for invented practice criteria and human-entered points only. No grade, student, ranking, judgment or decisions.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file action, media action, scheduling, messaging or grading decision nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers are exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Observation time must be within these inclusive bounds. No inferred timezone or locale.

## Configuration
scope exerciseAlias/rubricRevision/version/scopeRef/effectiveAt/allowExempt boolean; criteria criterionKey/criterionRowId/same scope/maximumPoints positive integer/requirementRef; scoreRecords criterionKey/recordId/same scope/state recorded,not_scored,exempt/score whole integer 0..maximumPoints if recorded and null otherwise/evidenceRef/observedAt. Exempt only when allowed by scope. Sum and comparable max only when all required evidence complete or explicitly exempt, excludes exempt points; no grading outcome. Zero explicit.

## Independent expected synthetic result
A recorded zero, B explicit exempt, C not scored, D missing admin held, E missing. 1/5 recorded coverage, sum and comparable max null.

Review results, reason, unclassified records, and reviewRequired. Known logical keys remain in the denominator when administrative ID missing; unknown required identities make coverage undefined. Unclassified records separate from valid assessed values. A match is narrow supplied-record arithmetic, not an independent authenticity or operational verification. No external actions.

## Limits
Metadata-only; no real media, music, audio, copyrighted art, actual card catalogs, real names, real school records, trading, valuations, grading decisions, academic judgments, file scans, backups or restoration. No actual account access or payments.

## Verification
Offline tests included in parent test-workflows.cjs. Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
