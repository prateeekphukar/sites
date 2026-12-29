# Print page trim and bleed geometry reconciliation

**Category:** Print metadata • **Manual only** • **Synthetic starter**

Compare supplied trim and bleed bounding geometry in the same physical unit with declared width/height, tolerance and per-side minimum margins; use signed coordinates.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance, use the editor workflow menu to import `workflow.json`. Keep inactive. Confirm Manual Trigger → Synthetic fixture (Code v2, JavaScript / Run Once for All Items) → Review (same mode).
2. Execute only the supplied synthetic fixture first. Compare terminal node JSON to the outcome below. There are no credential, API, file mutation, message, payment, scheduling or external request nodes.
3. If import fails, recreate those three built-in nodes and paste the two `jsCode` strings into the corresponding Code nodes. Connect in order. Verify the sample before adapting.
4. If adapting, replace the fixture object with a single private envelope that matches the following configuration. Explicit cutoff in ISO minute `YYYY-MM-DDTHH:MMZ` or signed offset, e.g. `2027-01-31T17:30+05:30`. Timestamps are normalized to UTC; no inferred locale or seconds. All IDs/references use exact nonblank trimmed text up to 80 characters. Every input array bounded to 10,000 rows. Use one reconciled snapshot and preserve evidence separately; ambiguous evidence requires human review.
5. Executions may retain inputs/outputs. Use fictional aliases here; actual records belong in private authorized instances under appropriate access/retention. Do not enter actual media, transcripts, music, images, third-party artwork, client names, private file paths, links, credentials or account data in a shared workflow.

## Configuration
targets: pageId/version/unit in or mm/trimWidth/trimHeight positive decimal strings/trimTolerance nonnegative/minBleed object left,right,top,bottom nonnegative decimal strings/targetRef; observedPages: pageId/version/unit/trimBox and bleedBox each left,top,right,bottom signed decimal strings up to six fractional digits, increasing right/down axes; recordId/evidenceRef/observedAt. Exact decimal integer arithmetic, no unit conversion. Margins from observed box differences; negative margin indicates containment failure.

## Worked synthetic result
P1 exact geometry and 3mm sides; P2 left and bottom each deficient1mm; P3 trim width100.2 vs100±0.1 mismatch; P4 left margin -1, required deficit4, fails containment; P5 wrong version held.

Inspect `results`, held reasons and unlinked records (invalid identities), then `reviewRequired`. A matched record means supplied evidence conforms to the narrow check, not that evidence is authentic or complete. Empty or unresolved authoritative denominator is null rather than a zero or pass. Counts are distinct known source/partition/pair/copy/member IDs, not raw evidence rows; unlinked rows remain separate. Unlinked or held rows require review. No action is taken.

## Scope and limits
Metadata-only arithmetic/evidence review over fictional aliases. No actual media, transcripts, music, images, artwork or direct file reads/writes. No translation, audio synchronization judgment, automatic resizing/transforms, output production or print compliance/quality certification. Supplied metadata is not independently authenticated.

## Verification
Actual embedded Code nodes executed in isolated Node VM tests, with independently asserted fixtures, malformed/negative cases and topology checks. No installed n8n instance or native import/runtime verified; native compatibility remains unverified. Original code and SVG; no marketplace asset reuse.

[Official workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
