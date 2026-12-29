# Digital edition logical item format reconciliation

**Manual only • Synthetic starter • Inactive**

Compare advertised logical item count separately from a unique required item-format matrix and independently recorded file aliases. No actual digital files/listing claims.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, filesystem action, URL navigation, extraction, packaging, download or upload nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. No inferred timezone, platform names, actual file paths or URLs.

## Configuration
scope editionAlias/releaseRevision/version/scopeRef/effectiveAt/claimedItemCount nonnegative integer; expectedItems baseItemAlias/itemRowId/same scope/requiredFormats array unique opaque aliases 1..50/requirementRef; deliveredFiles fileRecordId/baseItemAlias/formatAlias/same scope/evidenceRef/observedAt. Exactly one valid record per required (base,format), duplicate and missing distinct; extra format held even if required set otherwise complete. Declared logical count independent of raw file count. Known item/format denominator retained missing admin. Readiness only full matrix and accurate claimed logical count.

## Independent expected synthetic result and counterexample
Four raw files but base A PDF duplicates, A XLSX exact, B PDF exact, B XLSX missing. 2 declared items, claimed4 false, 2 of4 exact-once combinations, 0 fully complete logical items. Claim2 alone still incomplete.

Review reason, route and reviewRequired. Known demanded synthetic keys retained when administrative evidence missing. Invalid/unclassified records separate from known evidence; no implicit zero or approval. Match is narrow record arithmetic, not actual compatibility, security or compliance assurance.

## Limits
Metadata only; no actual paths/URLs, filesystem scanning, extraction, account/permission access, secrets, real file hashes/content, customer records, platform software/price claims, security/compliance/marketing or licensing advice, network calls or publishing actions. Synthetic name strings and opaque alias IDs only.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
