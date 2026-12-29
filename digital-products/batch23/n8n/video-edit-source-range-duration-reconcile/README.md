# Video edit source range duration reconcile

**Manual only • Synthetic starter • Inactive**

Compare synthetic source-range numerical metadata to independently reported segment duration. No actual media, editing or timing reconstruction.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file action, media action, scheduling, messaging or grading decision nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers are exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Observation time must be within these inclusive bounds. No inferred timezone or locale.

## Configuration
scope projectAlias/version/scopeRef/effectiveAt; segments segmentKey/segmentRowId/projectAlias/clipAlias/sourceRevision/version/sourceDurationMs positive integer/inMs and outMs nonnegative integers/rangeRef; durationRecords same segment/project/clip/revision/version/sourceDurationMs/inMs/outMs/recordId/reportedDurationMs nonnegative integer/evidenceRef/observedAt. Half-open [in,out), out>in and out<=source duration. Exact range metadata, calculated difference = out−in−reported. No actual media.

## Independent expected synthetic result
A 2000 vs 2000 exact, B 2000 vs 1800 difference +200, C zero length held, D missing admin held, E missing evidence held. 1/5 exact, 20%.

Review results, reason, unclassified records, and reviewRequired. Known logical keys remain in the denominator when administrative ID missing; unknown required identities make coverage undefined. Unclassified records separate from valid assessed values. A match is narrow supplied-record arithmetic, not an independent authenticity or operational verification. No external actions.

## Limits
Metadata-only; no real media, music, audio, copyrighted art, actual card catalogs, real names, real school records, trading, valuations, grading decisions, academic judgments, file scans, backups or restoration. No actual account access or payments.

## Verification
Offline tests included in parent test-workflows.cjs. Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
