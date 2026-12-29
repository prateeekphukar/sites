# Explicit-Cost Landed Purchase Tier Comparison

**Practical use:** A small retailer wants to compare supplier quote tiers when minimum order quantities and carton multiples may make low unit costs more expensive overall.

![Illustration](diagram.svg)

```sh
node run.mjs landed-tiers landed-tiers/sample.json
```

## Input

- `demandUnits`: whole units from 1 to 1,000,000.
- `currencyCode`: a three-uppercase-letter label such as USD. All numbers must use the same monetary minor unit; the label does not establish currency validity or convert anything.
- `tiers`: 1–100 mutually exclusive alternatives, with unique nonblank labels.
- Each alternative has `minimumUnits`, `packMultiple` (integers 1–1,000,000), `unitPriceMinor` (0–100,000,000), and explicitly supplied whole minor-unit `freightMinor`, `explicitDutyMinor`, `otherFixedMinor` (each 0–1,000,000,000). Enter zero openly if none applies. Do not guess a missing tariff or quote.
- All fixed costs must be accurate for the computed order quantity and quote tier. Check actual quote validity before comparing.

## Output and calculation

Ordered units = ceil(max(demand, minimum)/packMultiple) × packMultiple. Goods cost = units × unit price. Add the three explicitly supplied cost totals; disclose surplus. All money totals are exact safe integers within input caps. Per-purchased-unit and per-demand-unit-if-no-credit figures are rational minor-unit fractions to avoid silent rounding. Lowest submitted total options include ties; they are not purchasing recommendations.

Synthetic example: demand 125 units. Standard carton orders 125 units, total 32,600 minor units; Bulk orders 200, total 39,200 minor units and surplus 75. Bulk has cheaper price per purchased unit but higher purchase total. The tool neither predicts future sales nor places orders.

**Limitations:** A comparison of two explicit alternatives, not a tax/duty/freight estimate, landed-cost legal determination, currency conversion, inventory optimization or guaranteed purchasing decision. Supplier lead time, spoilage, discounts not supplied, tier ceilings, storage cost and other conditions need separate review.
