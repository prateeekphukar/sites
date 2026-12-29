# Support Ticket Triage Desk

Route support issues by impact, urgency and evidence; keep handoffs clear.

**Workflow:** Receive → Classify → Assign → Resolve

## Import & configure

1. Import this Markdown page into Notion. Import `data.csv` separately as a database.
2. Link or move that database under the page; the CSV does not create views, formulas or automation.
3. Edit property types to match the table below. First column is the title. Delete or replace the fictional examples.
4. Optionally convert the provided original `cover.svg` to PNG and set it as the page cover.

| Property | Suggested Notion type |
|---|---|
| Ticket reference | Title |
| Issue category | Select |
| Impact 1–3 | Number |
| Urgency 1–3 | Number |
| Priority score | Number |
| Assigned role | Select |
| Received date | Date |
| Target review date | Date |
| State | Select |
| Resolution evidence ref | Text |
| Next action | Text |

## Workflow

1. Record a ticket reference, not full customer messages. Classify the category and verify the issue with minimal safe evidence.
2. Rate impact 1 = minor, 2 = impaired use, 3 = blocked core task; urgency 1 = can wait, 2 = timely, 3 = immediate. Score = impact × urgency.
3. Assign an accountable role, set a realistic review target, and escalate safety/security/privacy issues through the authorized channel irrespective of score.
4. Set Resolved only after a confirmed outcome exists and an evidence reference is recorded. Keep customer communication in the approved support channel.

## Suggested views

- Triage queue — filter State not Resolved, sort Priority score descending.
- By owner — group Assigned role.

## Example quality check

DEMO-001 has score 9; DEMO-002 score 1. Scores prioritize review, not SLA promises.

## Data and workflow boundaries

Never paste credentials, full customer messages, medical details or sensitive screenshots into this template. No automatic replies.

This kit is a portable Markdown + CSV + SVG source package. It is not a live Notion database or an integration.
