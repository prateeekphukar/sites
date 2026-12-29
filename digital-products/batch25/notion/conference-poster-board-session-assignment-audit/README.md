# Poster Board Session Assignment and Revision Evidence Review

Product ID: B25-N03 (corrective scope; same workflow)

Compare synthetic poster board/session assignment with separate current accepted abstract decision receipt and separate final poster asset revision/linkage evidence. This is record-only, no actual assignment, submission or judging.

**Workflow:** Declare expected slot and revision → Match accepted-decision receipt → Match final linked asset → Check occupancy and review holds

## Import and configure
1. Import this Markdown and data.csv separately to a new Notion page and database; link the database. Native import unverified.
2. Row is title; all aliases/revisions/evidence are Text, state/gate/outcome Select, conflicting keys Text. Manual review annotations, no automatic formulas.
3. Combined CSV contains separately recorded evidence columns, not inferred from the assignment. Keep an authoritative expected inventory plus independent decision and final asset records separate; verify aliases against those source records and compare rows after any change. Shared receipt/asset aliases permitted only if each attestation tuple is identical, never derive them from poster slot.
4. Optionally convert cover.svg to PNG and upload page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Board key | Text |
| Event | Text |
| Layout revision | Text |
| Session | Text |
| Board | Text |
| Expected poster | Text |
| Expected abstract | Text |
| Current abstract revision | Text |
| Expected asset revision | Text |
| Assignment ID | Text |
| Assignment evidence | Text |
| Observed poster | Text |
| Assignment state | Select |
| Decision event | Text |
| Decision abstract | Text |
| Decision revision | Text |
| Decision state | Select |
| Decision receipt | Text |
| Asset event | Text |
| Asset poster | Text |
| Observed asset revision | Text |
| Linked abstract | Text |
| Linked abstract revision | Text |
| Asset state | Select |
| Asset evidence | Text |
| Decision gate | Select |
| Asset gate | Select |
| Conflicting keys | Text |
| Outcome | Select |

## Review procedure
1. Declare: exact fictional event/layout revision and required session/board slot, independent expected poster alias, expected abstract alias and current accepted abstract revision, expected final poster asset revision. One board and poster per session; distinct-session reuse allowed. Required key denominator fixed.
2. Validate assignment: exactly one independent assignment row per required slot; unique admin/evidence ID, exact event/layout/session/board and poster alias, explicit confirmed/withdrawn/unassigned. Unknown, duplicate, stale, extra, invalid or missing record held. Withdrawn/unassigned known but not confirmed; missing admin holds even with correct independent attestations.
3. Validate accepted abstract attestation independently of assignment: decision event and abstract alias and revision must match expected, explicit accepted decision and nonempty receipt. Pending/declined not accepted, missing receipt/field held; never infer accepted from assignment. A receipt may corroborate multiple sessions only for identical event/abstract/revision/state; conflicting reuse holds affected records.
4. Validate final asset attestation independently: explicit final state, same event/poster and expected asset revision, exact linked abstract alias and current abstract revision plus nonempty asset evidence ID. Must agree with assignment poster as well as declared poster. Missing, wrong/stale asset or linkage held even if board and poster exact. Asset evidence may recur only for identical attestation tuple; conflicts held.
5. Cross-check every declared or recorded confirmed board/slot claim, and poster exclusivity in same session (same board across sessions valid). Conflicting duplicate slots or poster occupancy hold all affected keys; preserve conflict refs. Unknown record types separate and hold related known keys. Do not treat stale independent evidence as acceptable merely because assignment is exact.
6. Report: one result per required logical slot; show separately observed assignment state, decision and asset gates (matched/current vs missing, stale/mismatch, not accepted/not final), conflict key list and grounded review reason. Verified only exact valid confirmed assignment with both independent gates and no conflicts. All unresolved held; no actual approvals, submission, assignment, judging, venue or physical layout advice.

## Manual views
- Required slot inventory grouped by session/board and compared to independent expected aliases and revisions.
- Independent decision gate missing/current mismatch/not accepted; independently final asset gate missing/stale/not final. Keep both visible together; an otherwise exact slot cannot clear either failed gate.
- Same-session conflicting occupancy and withdrawn/unassigned states; unclassified separate, keep missing admin records held.

## Independent example check
K1 and K4 both match current accepted AR2 receipt plus final PR2 linked AR2, different sessions legitimately reuse same poster and identical attestation. K2 ordinary board/poster matching alone would pass, but accepted AR1 and final PR1 linked AR1 are stale and must hold. K3 PR1 stale even with current accepted AR2. K5 pending/no receipt and K6 accepted/no receipt hold. K7/K8 competing same-session poster hold, K9 withdrawn, K10 missing admin. Ten required keys, two verified, eight held, one unclassified. Decision gate current match count 7; asset gate current match count 7, but neither means verified assignment in isolation. Compare the separate prompt example for exact gate values.

## Limits
Synthetic only: no manuscript or abstract text, presenters, actual assets/files, people, submission/decision evaluation/judging, actual poster placement, floorplans or venue/safety advice, external contact. Unknown and missing distinct from withdrawn/unassigned, never remove known denominator. Original graphics and CSV, no native/model execution. [Batch demand references](../../DEMAND-AND-QUALITY.md).
