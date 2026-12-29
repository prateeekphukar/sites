# Referral Follow-Up Register

Track permission-based referrals and decide which warm introductions merit a manual follow-up.

**Workflow:** Permission → Introduction → Response → Close

## Import & configure

1. Import this Markdown page into Notion. Import `data.csv` separately as a database.
2. Link or move that database under the page; the CSV does not create views, formulas or automation.
3. Edit property types to match the table below. First column is the title. Delete or replace the fictional examples.
4. Optionally convert the provided original `cover.svg` to PNG and set it as the page cover.

| Property | Suggested Notion type |
|---|---|
| Referral label | Title |
| Referrer alias | Text |
| Context | Text |
| Contact basis | Select |
| Introduced date | Date |
| Last response date | Date |
| Next review date | Date |
| Follow-up decision | Select |
| Notes | Text |
| State | Select |

## Workflow

1. Record the referral context only as necessary and identify whether the prospective recipient invited or consented to the introduction.
2. Do not contact entries with no permission or opt-out. Mark them Closed or Do not contact.
3. For active entries, check the latest real response, prior history and contact basis before even drafting a follow-up.
4. Use Next review date to revisit your own decision. Record Closed, Referred or Active based on actual outcomes. No messages are sent by this register.

## Suggested views

- Permission gate — filter Contact basis not Explicit invitation or Confirmed consent.
- Review queue — filter Active and sort Next review date.

## Example quality check

Sample B must remain closed/no-contact; Sample A is an internal reminder to review a draft, not authorization to send.

## Data and workflow boundaries

Use aliases and minimal notes. The kit has no email addresses, scraping, enrichment or automatic follow-up feature.

This kit is a portable Markdown + CSV + SVG source package. It is not a live Notion database or an integration.
