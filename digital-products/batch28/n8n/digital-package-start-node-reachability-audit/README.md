# Digital package start node reachability audit

**Manual only • Synthetic starter • Inactive**

Traverse declared fictional graph from start and require reachable required targets through a separate declared guide/checkpoint. Also measure raw and bypass reachability and cycles. No URLs, navigation or file operations.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, filesystem action, URL navigation, extraction, packaging, download or upload nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. No inferred timezone, platform names, actual file paths or URLs.

## Configuration
scope releaseAlias/releaseRevision/version/scopeRef/effectiveAt/nodes unique aliases 3..50/startNode and checkpointNode distinct declared aliases/requiredNodes unique nonempty subset excluding start and checkpoint; edgeRecords edgeId/fromNode/toNode/same scope/evidenceRef/observedAt. Unique edge IDs/evidence and directed pair, invalid excluded. BFS raw shortest hops, through-checkpoint shortest directed walk (start→checkpoint + checkpoint→target), and bypass BFS excluding checkpoint. Raw reachable but no via-checkpoint path is held for required target. Bypass remains diagnostic, not necessarily invalid if a through-checkpoint path exists. Cycle membership via finite traversal; disconnected cycle separate, not automatically invalid if all required targets reachable via checkpoint. No URLs/path access.

## Independent expected synthetic result and counterexample
Start A, required guide C, target B and D. A→B, A→C, C→D, D→D cycle. Raw both required reachable, B raw hop1 but via checkpoint false, bypass true; D via checkpoint two hops. Only one of two required via guide, hold B. Add C→B: both via guide, B bypass remains true diagnostic, cycle D remains. Prior raw-reachability-only rule falsely passes.

Review reason, route and reviewRequired. Known demanded synthetic keys retained when administrative evidence missing. Invalid/unclassified records separate from known evidence; no implicit zero or approval. Match is narrow record arithmetic, not actual compatibility, security or compliance assurance.

## Limits
Metadata only; no actual paths/URLs, filesystem scanning, extraction, account/permission access, secrets, real file hashes/content, customer records, platform software/price claims, security/compliance/marketing or licensing advice, network calls or publishing actions. Synthetic name strings and opaque alias IDs only.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
