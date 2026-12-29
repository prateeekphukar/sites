# Lead Fit Qualification Board

Qualify incoming business enquiries against fit, scope and readiness before investing in a proposal.

**Workflow:** Capture → Score fit → Resolve gaps → Advance or hold

## Import & configure

1. Import this Markdown page into Notion. Import `data.csv` separately as a database.
2. Link or move that database under the page; the CSV does not create views, formulas or automation.
3. Edit property types to match the table below. First column is the title. Delete or replace the fictional examples.
4. Optionally convert the provided original `cover.svg` to PNG and set it as the page cover.

| Property | Suggested Notion type |
|---|---|
| Lead label | Title |
| Buyer type | Select |
| Requested outcome | Text |
| Fit 0–2 | Number |
| Scope clarity 0–2 | Number |
| Budget readiness 0–2 | Number |
| Timing 0–2 | Number |
| Total 0–8 | Number |
| Next clarification | Text |
| Review date | Date |
| Stage | Select |

## Workflow

1. Record only an enquiry received through a legitimate channel; use a lead label rather than copying private contact details.
2. Score fit, scope clarity, budget readiness and timing independently: 0 = unknown or poor, 1 = partial, 2 = strong. Sum the four values.
3. Choose a stage: Hold (0–3), Clarify (4–6) or Qualified (7–8), but override the score if access, consent or feasibility is missing.
4. Record the single highest-value clarification; set a review date. Qualified means ready to discuss, not an awarded contract.

## Suggested views

- Pipeline board — group by Stage.
- Review queue — filter Stage to Hold or Clarify, sort Review date ascending.

## Example quality check

The two fictional enquiries score 7 and 2 respectively. Recalculate the total after every score change.

## Data and workflow boundaries

Keep business identifiers minimal. This is an internal manual assessment tool; it does not send proposals or collect contacts.

This kit is a portable Markdown + CSV + SVG source package. It is not a live Notion database or an integration.
