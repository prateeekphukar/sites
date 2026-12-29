# Packaging Requirements Matrix

Make ordinary product packaging and handoff requirements explicit per item, with observable verification evidence.

**Workflow:** Define → Prepare → Inspect → Record

## Import & configure

1. Import this Markdown page into Notion, then import `data.csv` separately as a database.
2. Link the database to this page. CSV import does not create formulas, views or automation.
3. Convert fields to the suggested types below; the first field is the title. Replace or remove the two fictional sample records.
4. Optionally export the original `cover.svg` as PNG and apply it as the page cover.

| Property | Suggested Notion type |
|---|---|
| Requirement reference | Title |
| Product alias | Text |
| Package component | Select |
| Requirement | Text |
| Acceptance check | Text |
| Unit or specification | Text |
| Evidence reference | Text |
| Check date | Date |
| Result | Select |
| Blocking | Select |
| Corrective action | Text |
| Review date | Date |

## Workflow

1. Create one row for each explicitly agreed packaging requirement: components, counts, presentation, fit, labeling, protection or handoff. Use exact dimensions or counts only when provided.
2. Write an observable acceptance check and identify whether the requirement blocks release. Do not claim a standard or legal compliance simply because a check exists.
3. Record evidence from the actual inspected sample. Use Passed only for the tested criterion, Failed for mismatch and Not tested for unknown. Track corrective action independently.
4. Review all blocking rows and the current approved packaging specification before handoff. Do not ship or certify a product based on this matrix alone.

## Suggested views (manual configuration)

- Product matrix — group Product alias and Package component.
- Blockers — filter Blocking Yes and Result not Passed.

## Example quality check

Sample kit cannot be considered verified: sleeve count passed, but label proof remains untested.

## Data and workflow boundaries

Use ordinary non-regulated goods and fictional example specs. Keep private assets, confidential brand approvals and any regulated compliance requirements in the controlled workflow.

Portable Markdown + CSV + SVG package; not a live Notion database or external integration.
