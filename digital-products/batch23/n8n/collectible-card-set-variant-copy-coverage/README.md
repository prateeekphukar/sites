# Collectible set variant copy coverage

**Manual only • Synthetic starter • Inactive**

Compare distinct supplied owned-copy aliases against explicitly declared fictitious variant targets. No real card details, prices or condition/authentication.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file action, media action, scheduling, messaging or grading decision nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers are exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Observation time must be within these inclusive bounds. No inferred timezone or locale.

## Configuration
scope setAlias/setRevision/version/scopeRef/effectiveAt; expectedVariants baseCardAlias/variantKey plain,variant_a,variant_b/targetCount positive integer/variantRowId/same scope/requirement required,optional/requirementRef/recordSetComplete true/zeroOwnedAffirmed boolean; copyRecords baseCardAlias/variantKey/copyAlias unique across all pairs/recordId/same scope/state owned/not_owned/evidenceRef/observedAt. Only owned recorded copies count; zero owned requires affirmation, unknown scope suppresses numeric comparisons. Optional not denominator.

## Independent expected synthetic result
BASE-A plain owned2 target2 matched; BASE-A variant_a explicitly affirmed zero outstanding; BASE-B variant_b one matched; BASE-C missing admin held; BASE-D optional zero not denominator, EXTRA unknown separate. 2/4 required variant targets met, 50%.

Review results, reason, unclassified records, and reviewRequired. Known logical keys remain in the denominator when administrative ID missing; unknown required identities make coverage undefined. Unclassified records separate from valid assessed values. A match is narrow supplied-record arithmetic, not an independent authenticity or operational verification. No external actions.

## Limits
Metadata-only; no real media, music, audio, copyrighted art, actual card catalogs, real names, real school records, trading, valuations, grading decisions, academic judgments, file scans, backups or restoration. No actual account access or payments.

## Verification
Offline tests included in parent test-workflows.cjs. Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
