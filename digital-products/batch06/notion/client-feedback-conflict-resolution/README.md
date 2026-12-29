# Client Feedback Conflict Matrix

Product ID: B06-N04

Reconcile incompatible requests about the same version by distinguishing evidence, reviewer authority and final decision.

**Workflow:** Collect → Compare → Clarify → Record

## Import & configure

1. Import this Markdown page and import `data.csv` separately as a database.
2. Link the database to this page; the CSV does not create views, formulas or automation.
3. Set the property types below; replace the two fictional example rows.
4. Optionally convert `cover.svg` to PNG for use as a cover.

| Property | Suggested Notion type |
|---|---|
| Conflict reference | Title |
| Artifact reference | Text |
| Reviewed version | Text |
| Feedback A reference | Text |
| Reviewer A role | Text |
| Request A | Text |
| Feedback B reference | Text |
| Reviewer B role | Text |
| Request B | Text |
| Conflict classification | Select |
| Decision authority evidence | Text |
| Proposed clarification | Text |
| Resolution state | Select |
| Resolution evidence ref | Text |
| Applies to version | Text |
| Next review date | Date |

## Workflow

1. Record both feedback references and artifact versions; verify reviewer roles and decision authority.
2. Classify same-version incompatible, compatible, stale-version or authority unknown. Do not privilege the newest or loudest reviewer.
3. Produce a neutral clarification or compromise for the authorized owner; keep alternatives separate from a decision.
4. Record resolution evidence and exact version only once made. Substantive revision may require new approval; earlier approval may not cover it.

## Suggested views (manual)

- Group by Conflict classification and Resolution state.
- Filter Unresolved or missing decision authority evidence; sort Next review date.

## Example quality check

DEMO-01 is unresolved: conflicting CTA colors on Mock v3 and no final approver. DEMO-02 illustrates a compatible version-specific decision with fictional evidence, not publication.

## Data and workflow boundaries

Use references rather than confidential message copies. Not a legal dispute resolution, design approval or outbound messaging tool.

## Background source

- [Public background reading](https://docs.github.com/en/pull-requests/concepts/resolving-reviews): Background on version-specific review feedback; matrix and fictional examples original.

Portable Markdown + CSV + SVG. No live Notion database or external integration.
