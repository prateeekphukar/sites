# Named seat entitlement record audit

**Category:** Software seat records • **Manual only** • **Synthetic starter**

Compare manually declared active named-user allowance per workspace plan to distinct confirmed active seat records. No license vendor access or compliance rule extrapolation.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance, use the editor workflow menu to import `workflow.json`. Keep inactive. Confirm Manual Trigger → Synthetic fixture (Code v2, JavaScript / Run Once for All Items) → Review (same mode).
2. Execute only the supplied synthetic fixture first. Compare terminal node JSON to the outcome below. There are no credential, API, file mutation, message, payment, scheduling or external request nodes.
3. If import fails, recreate those three built-in nodes and paste the two `jsCode` strings into the corresponding Code nodes. Connect in order. Verify the sample before adapting.
4. If adapting, replace the fixture object with a single private envelope that matches the following configuration. Explicit cutoff in ISO minute `YYYY-MM-DDTHH:MMZ` or signed offset, e.g. `2027-01-31T17:30+05:30`. Timestamps are normalized to UTC; no inferred locale or seconds. All IDs/references use exact nonblank trimmed text up to 80 characters. Every input array bounded to 10,000 rows. Use one reconciled snapshot and preserve evidence separately; ambiguous evidence requires human review.
5. Executions may retain inputs/outputs. Use fictional aliases here; actual records belong in private authorized instances under appropriate access/retention. Do not enter real guest/student/account names, accessibility/health data, feedback text, private links, credentials or account data in a shared workflow.

## Configuration
scope workspaceAlias/version/scopeRef/policy confirmed_active_named_only; plans planAlias/planRowId/workspaceAlias/version/approvedAllowance nonnegative integer/asOf exactly cutoff/approvalRef; seats seatAlias/planAlias/userAlias/workspaceAlias/version/status active/inactive/pending/observedAt/evidenceRef. Only confirmed active counts; pending held. Duplicate seat ID globally, duplicate active user within plan held. If unresolved rows remain, known active lower bound only; free seats null, not a purchase suggestion. No actual portal or license terms interpretation.

## Worked synthetic result
PLAN-A 2 active vs allowance1, recorded overage1; PLAN-B 1 valid active and pending held, free seats null; PLAN-C allowance0, inactive excluded, verified-record free0.

Inspect `results`, held reasons and unlinked records (invalid identities), then `reviewRequired`. A matched record means supplied evidence conforms to the narrow check, not that evidence is authentic or complete. Empty or unresolved authoritative denominator is null rather than a zero or pass. Counts are distinct known source/partition/pair/copy/member IDs, not raw evidence rows; unlinked rows remain separate. Unlinked or held rows require review. No action is taken.

## Scope and limits
Metadata-only arithmetic/evidence review over fictional aliases. No venue or dietary/medical safety claim, relationship inference, actual seating or catering order, grading, student contact, actual peer assignment, account access, license purchase/removal, compliance claim or employment decision. Supplied evidence is not independently authenticated.

## Verification
Actual embedded Code nodes executed in isolated Node VM tests, with independently asserted fixtures, malformed/negative cases and topology checks. No installed n8n instance or native import/runtime verified; native compatibility remains unverified. Original code and SVG; no marketplace asset reuse.

[Official workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
