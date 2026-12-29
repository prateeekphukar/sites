# Category weight allocation evidence audit

**Manual only • Synthetic starter • Inactive**

Audit invented configuration weight percentages and exact independent category evidence only. No students, grades, recommended weighting or policy decisions.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file action, media action, scheduling, messaging or grading decision nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers are exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Observation time must be within these inclusive bounds. No inferred timezone or locale.

## Configuration
scope courseConfigAlias/configRevision/version/scopeRef/effectiveAt; expectedCategories categoryKey/categoryRowId/same scope/weightPercent numeric 0..100 with ≤2 fractional places/requirement required,optional/requirementRef; weightRecords categoryKey/recordId/same scope/weightPercent/evidenceRef/observedAt. Convert to exact integer basis points (10000=100.00); compare exact per-category values, hold mismatch. Optional excluded from required total, supplied optional records still reviewed. Missing required/admin/unclassified holds total; signed gap observed required sum minus10000. No weighting recommendations.

## Independent expected synthetic result
A 40%, B 60%, C explicit zero exact; D optional absent. Required total 10000 basis points, signed gap 0, exact true.

Review results, reason, unclassified records, and reviewRequired. Known logical keys remain in the denominator when administrative ID missing; unknown required identities make coverage undefined. Unclassified records separate from valid assessed values. A match is narrow supplied-record arithmetic, not an independent authenticity or operational verification. No external actions.

## Limits
Metadata-only; no real media, music, audio, copyrighted art, actual card catalogs, real names, real school records, trading, valuations, grading decisions, academic judgments, file scans, backups or restoration. No actual account access or payments.

## Verification
Offline tests included in parent test-workflows.cjs. Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
