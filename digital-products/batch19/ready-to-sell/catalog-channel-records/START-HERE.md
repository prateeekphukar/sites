# Catalog Channel Records | Quick start

Two private record-review workbooks, not an integration or listing update tool. All included sample aliases are fictional.

## 1. Review channel variant mapping

Open `catalog-channel-variant-key-crosswalk.xlsx`; read Start Here and review the Tracker examples. Enter one required exact master product/variant/revision and destination channel/market per row, even when a matching observation is missing. Record the observed identifiers as entered evidence, with the same exact key and timestamps inside the declared scope. A listing can contain multiple distinct variant aliases, but the same external listing/variant key within a channel/market cannot be assigned to competing master mappings. Missing, duplicate, unlinked or unexpected entries need separate human review.

Review the dashboard counts by editable channel group. They do not verify actual live listings.

## 2. Check recorded price snapshots

Open `catalog-channel-price-snapshot-reconcile.xlsx`. Declare the exact product/variant/revision/channel/market and Base or Sale price type, currency, evidence and numeric minor units. Separately enter observed same-key evidence within the cutoff; zero is recorded numeric data, not blank. Compare only matching currency and price basis. Observed minus declared is shown for comparable rows; no currency pooling. The chart shows counts of review outcomes per currency, not currency values. This tool does not suggest prices, taxes, discounts, fees or FX.

Both workbooks have 200 prepared rows through row 205. Replace only white inputs; retain teal formulas, validation and charts. Make a private copy and import it to Google Sheets if desired. Specific native import and test evidence is in the source QA notes; native visual appearance is not asserted.

No external lookup, real brand or listing data, scraping, price recommendations, publication, stock changes or account actions. The public original components are available in the Peedeefff development repository. This package is convenience packaging and not exclusive source material.
