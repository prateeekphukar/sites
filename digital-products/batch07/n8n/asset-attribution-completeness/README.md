# Asset attribution record completeness

**Category:** Creator operations • **Manual only** • **Synthetic starter**

Review planned uses against supplied attribution records. Check usage ID/asset/version, exact placement format and presence of creator, title, source reference and credit text; detect duplicates and missing notes. Output does not emit or invent credit lines.

![Workflow diagram](diagram.svg)

## Setup
1. In a private test n8n instance, create a blank workflow and import the supplied `workflow.json` through the editor's workflow menu. Confirm Manual Trigger → Synthetic fixture (Code v2) → Check supplied credit fields (Code v2).
2. Keep inactive and inspect both Code nodes. Execute manually and review the final node's JSON. No credentials, destinations, automatic triggers or actual account changes.
3. Fallback if import is rejected: recreate those three built-in nodes, set both Code nodes to JavaScript / Run Once for All Items, copy their respective `jsCode` values from the JSON, and connect them left to right. Run with synthetic input.
4. Input and execution output may be retained in n8n. Use authorized private data only after evaluating retention, permissions and safe testing.

## Configuration
`planned` rows with unique usageId, assetId, version and creditFormat (`caption`, `footer`, `credit-page`, `inline`, `metadata`). Each credit record needs matching identifiers/format plus creator/title/sourceRef/creditText. SourceRef is a supplied text reference, not a fetched URL or verified source. Use exact IDs.

## Expected fixture result
U1 supplied fields complete; U2 missing creator and wrong format; U3 ambiguous duplicated credit records; U4 missing record. No generated attribution or rights verification.

## Limits and safeguards
Completeness is not accuracy, authenticity, legal attribution compliance, licensing permission, creator identity proof or source validation. Do not infer/fabricate rights, creator identity or credit wording; verify original source and actual applicable terms before publication.

## Verification
Offline Node VM tests verify imported-format JSON structure, node versions, connections, exact embedded fixtures and business code outputs plus negative cases. Actual n8n import/runtime is **not verified**: no n8n executable or instance was available. Original logic and diagram.

[Import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data envelope](https://docs.n8n.io/data/data-structure/)
