# Warranty evidence record readiness

**Category:** Household organization • **Manual only** • **Synthetic starter**

Compare supplied claim facts and receipt/issue references against explicit purchase records. Flag missing or duplicated purchase records, item/date/receipt mismatches and invalid claim-date sequence. No warranty terms or legal entitlement determination.

![Workflow diagram](diagram.svg)

## Setup
1. In a private test n8n instance, create a blank workflow and import the supplied `workflow.json` through the editor's workflow menu. Confirm Manual Trigger → Synthetic fixture (Code v2) → Check claim evidence (Code v2).
2. Keep inactive and inspect both Code nodes. Execute manually and review the final node's JSON. No credentials, destinations, automatic triggers or actual account changes.
3. Fallback if import is rejected: recreate those three built-in nodes, set both Code nodes to JavaScript / Run Once for All Items, copy their respective `jsCode` values from the JSON, and connect them left to right. Run with synthetic input.
4. Input and execution output may be retained in n8n. Use authorized private data only after evaluating retention, permissions and safe testing.

## Configuration
Set `asOf` ISO date, provide `purchases` with purchaseId, itemId, purchaseDate, receiptRef. Rows need claimId, purchaseId, itemId, purchaseDate, claimDate, receiptRef, issueEvidenceRef. IDs and references compare exactly. Claims must be on or after purchase date and on or before asOf.

## Expected fixture result
C1 evidence-record ready, C2 receipt mismatch and absent issue reference held, C3 missing purchase and future claim date held. Zero filings or eligibility decisions.

## Limits and safeguards
Purchase and issue references are not opened, verified or transmitted. No warranty duration, contract, exclusions, legal rights, provider requirements, entitlement, reimbursement or filing advice. A ready record only means the supplied references align.

## Verification
Offline Node VM tests verify imported-format JSON structure, node versions, connections, exact embedded fixtures and business code outputs plus negative cases. Actual n8n import/runtime is **not verified**: no n8n executable or instance was available. Original logic and diagram.

[Import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data envelope](https://docs.n8n.io/data/data-structure/)
