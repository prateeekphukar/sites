# Supplier Performance Scorecard

Track actual supplier performance by observation window, with clear order and inspection denominators instead of subjective vendor ranking.

**Workflow:** Observe → Measure → Review → Improve

## Import & configure

1. Import this Markdown page into Notion, then import `data.csv` separately as a database.
2. Link the database to this page. CSV import does not create formulas, views or automation.
3. Convert fields to the suggested types below; the first field is the title. Replace or remove the two fictional sample records.
4. Optionally export the original `cover.svg` as PNG and apply it as the page cover.

| Property | Suggested Notion type |
|---|---|
| Review reference | Title |
| Supplier alias | Text |
| Period start | Date |
| Period end | Date |
| Orders due | Number |
| Orders on time | Number |
| On-time rate % | Number |
| Units inspected | Number |
| Units accepted | Number |
| Acceptance rate % | Number |
| Source evidence | Text |
| Review action | Text |
| State | Select |

## Workflow

1. Choose one supplier and one defined review period. Count all orders due in the window; on-time means received no later than the agreed due time or another documented metric definition.
2. Calculate on-time rate = on-time orders ÷ orders due × 100. Calculate acceptance rate = accepted inspected units ÷ inspected units × 100. If the denominator is zero or evidence incomplete, leave rate blank and explain; never substitute 0%.
3. Verify 0 ≤ on-time ≤ due and 0 ≤ accepted ≤ inspected. Keep order-level and unit-level metrics separate. Record source references and note limited sample sizes or changed terms.
4. Use observed trends to plan a manual review; do not rank, penalize, renew contracts, contact vendors or make purchases solely on these numbers.

## Suggested views (manual configuration)

- Period review — filter Period start/end and group Supplier alias.
- Action queue — filter State Review or Follow-up; sort Period end.

## Example quality check

A: 8/10 = 80% on time, 48/50 = 96% accepted; B: 5/5 = 100% on time, 20/20 = 100% accepted. B’s smaller denominators limit comparison.

## Data and workflow boundaries

Use aliases and evidence references, not actual confidential pricing or contracts. Sample data is fictional. No financial analysis or autonomous contact.

Portable Markdown + CSV + SVG package; not a live Notion database or external integration.
