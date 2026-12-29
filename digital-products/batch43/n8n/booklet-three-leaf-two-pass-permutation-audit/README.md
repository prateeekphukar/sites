# Three leaf two pass permutation audit

**Manual only • Synthetic starter • Inactive**

Compare ordered synthetic aliases against declared permutation.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope bookletAlias, revision, unit "count", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope bookletAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Literal identifiers 1–80 characters, initial alphanumeric, remainder alphanumeric/underscore/hyphen; wildcard/blank rejected. Administrative and evidence identifiers are distinct across all evidence rows and scope; positional slot aliases additionally independent. Arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
records one pass reverse/same; first and second exactly three individually evidenced position rows 1..3 each, each unique literal slotAlias/recordId/evidenceRef, value distinct literal alias from same set. claims one independent scoped marker. Derive expected order, count equal-position matches and mismatches; known-set wrong order held.

## Independent expected synthetic result and counterexample
A,B,C reverse gives C,B,A matches3 mismatch0. C,A,B matches1 mismatch2 despite equal set.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Synthetic count and ordering records only. No real PDF, files, pages, content, machine printing/settings, artwork or copyrighted materials, network, credentials or activation.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
