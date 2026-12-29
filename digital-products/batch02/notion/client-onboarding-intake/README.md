# Client Onboarding Intake Desk

Gather a confirmed client’s requirements, content and approvals before work starts.

**Workflow:** Scope → Assets → Access → Ready

## Import & configure

1. Import this Markdown page into Notion. Import `data.csv` separately as a database.
2. Link or move that database under the page; the CSV does not create views, formulas or automation.
3. Edit property types to match the table below. First column is the title. Delete or replace the fictional examples.
4. Optionally convert the provided original `cover.svg` to PNG and set it as the page cover.

| Property | Suggested Notion type |
|---|---|
| Intake item | Title |
| Project alias | Text |
| Requirement type | Select |
| Requested from | Text |
| Due date | Date |
| Received date | Date |
| Verification | Select |
| Blocking | Select |
| Evidence reference | Text |
| Next step | Text |

## Workflow

1. Add one row per required brief item: scope, acceptance criteria, content, asset rights, access and approver. Use aliases for people and external evidence references.
2. Mark Blocking as Yes when work cannot safely proceed without that specific item. A received item is not verified until checked.
3. Use Verified only after the agreed owner confirms scope or rights or the provided access works. Never store a password, API key or invite token here.
4. Before starting, filter Blocking = Yes and Verification != Verified. If anything remains, continue only with independent, agreed tasks.

## Suggested views

- Intake board — group by Verification.
- Blockers — filter Blocking = Yes and Verification is not Verified.

## Example quality check

Demo Bakery is not ready: one blocking item is verified; staging access remains awaiting.

## Data and workflow boundaries

Do not upload production credentials, personal identity records or sensitive client assets to this template.

This kit is a portable Markdown + CSV + SVG source package. It is not a live Notion database or an integration.
