# Batch 04 legacy repair: native Google Sheets QA

Seven original repaired XLSX workbooks were privately converted to native Google Sheets using synthetic examples. Exact source SHA-256 digests are listed below. Native calculations were read via the Google Sheets connector after conversion and after each controlled input mutation. This report contains no account, document or chart IDs, private links, or real business records.

**Result:** 7/7 native conversions; 35/35 baseline KPI values matched; 17/17 independent mutation cases matched all listed expected cells; 17/17 restoration checks confirmed original input values and baseline KPI values. All seven imported Dashboard chart objects had the intended titles; sample and near-end row validation metadata were inspected. Native visual rendering and all possible inputs remain unverified. No production data or external actions.

## Method and scope

Baseline is Dashboard C6:C10, in the order documented on each sheet. Each mutation used a fresh baseline state; after reading results, original edited input cells and baseline KPIs were restored and reread. The first mutation in each workbook clears its actual sample logical key and populates a permitted category in B204 to independently verify the partial-row guard near the end of the table. Blank means no observed effective value, not numeric zero. Results below are observed from actual native calculations, not XLSX cached values.

## Per-workbook evidence

### event-expense-forecast-variance.xlsx

Source SHA-256: `b73907d6aa1af30feac2f16f80419ed0715471e480d51ab6004cc459f7aa4317`

- Native Dashboard chart: **Assessed Forecast vs Approved Budget** (chart object present).
- Sample-row validations: Tracker!B6 (ONE_OF_LIST), Tracker!C6 (NUMBER_BETWEEN), Tracker!D6 (NUMBER_BETWEEN), Tracker!E6 (NUMBER_BETWEEN).
- Observed baseline Dashboard C6:C10: `1150, 1150, 70, 0, 0`.

- **expense_missing_alias** (Tracker!A6 = blank, Tracker!B204 = Venue): C6:C10 = `650, 630, 50, 0, 2`; Tracker!H6 = Unlinked; Tracker!F6 = blank; Tracker!G6 = blank; Dashboard!C12 = blank; Dashboard!D12 = blank; Tracker!H204 = Unlinked. Matched expected; restoration verified.
- **expense_unknown_remaining** (Tracker!E6 = blank): C6:C10 = `650, 630, 50, 1, 0`; Tracker!H6 = Held; Tracker!F6 = blank; Dashboard!C12 = blank; Dashboard!D12 = blank. Matched expected; restoration verified.
- **expense_zero_remaining** (Tracker!E6 = 0): C6:C10 = `1150, 1030, 50, 0, 0`; Tracker!F6 = 400; Tracker!G6 = 100; Dashboard!C12 = 500; Dashboard!D12 = 400. Matched expected; restoration verified.

### equipment-downtime-impact-estimator.xlsx

Source SHA-256: `c06d81f21a8be74340a1f8fb724fb37697cd4dcde61d2a9562a66912d525659a`

- Native Dashboard chart: **Assessed Impact Components by Asset Category** (chart object present).
- Sample-row validations: Tracker!B6 (ONE_OF_LIST), Tracker!C6 (DATE_BETWEEN), Tracker!D6 (NUMBER_BETWEEN), Tracker!E6 (NUMBER_BETWEEN), Tracker!F6 (NUMBER_BETWEEN).
- Observed baseline Dashboard C6:C10: `4, 8, 710, 0, 0`.

- **downtime_missing_alias** (Tracker!A6 = blank, Tracker!B204 = Production): C6:C10 = `3, 6, 480, 0, 2`; Tracker!I6 = Unlinked; Tracker!G6 = blank; Tracker!H6 = blank; Dashboard!C12 = blank; Dashboard!D12 = blank; Tracker!I204 = Unlinked. Matched expected; restoration verified.
- **downtime_unknown_rate** (Tracker!E6 = blank): C6:C10 = `3, 6, 480, 1, 0`; Tracker!I6 = Held; Dashboard!C12 = blank; Dashboard!D12 = blank. Matched expected; restoration verified.
- **downtime_zero_rate** (Tracker!E6 = 0): C6:C10 = `4, 8, 510, 0, 0`; Tracker!G6 = 0; Tracker!H6 = 30; Dashboard!C12 = 0; Dashboard!D12 = 30. Matched expected; restoration verified.

### accessibility-qa-severity-closure-metrics.xlsx

Source SHA-256: `1c4ea66337052cd39a1a994abb9695f9c24289ff229aa2e10b19f8251ee009dd`

- Native Dashboard chart: **Assessed Open vs Verified-closed Findings by Severity** (chart object present).
- Sample-row validations: Tracker!B6 (ONE_OF_LIST), Tracker!D6 (DATE_BETWEEN), Tracker!E6 (ONE_OF_LIST), Tracker!F6 (DATE_BETWEEN).
- Observed baseline Dashboard C6:C10: `5, 0.6, 1, 0, 0`.

- **access_missing_alias** (Tracker!A6 = blank, Tracker!B204 = Critical): C6:C10 = `4, 0.75, 0, 0, 2`; Tracker!H6 = Unlinked; Tracker!H204 = Unlinked. Matched expected; restoration verified.
- **access_unknown_severity** (Tracker!B6 = blank): C6:C10 = `4, 0.75, 0, 1, 0`; Tracker!H6 = Held; Tracker!G6 = blank; Dashboard!C12 = 0. Matched expected; restoration verified.
- **access_missing_cutoff** (Dashboard!C3 = blank): C6:C10 = `0, blank, blank, 5, 0`; Tracker!H6 = Held; Tracker!G6 = blank; Dashboard!C12 = 0. Matched expected; restoration verified.

### lead-to-sale-funnel-conversion.xlsx

Source SHA-256: `61dbf0885c1b47bc8269b6187b63555b3cc4b8a6e15a2771f1f0485eced1d6ce`

- Native Dashboard chart: **Assessed Qualified → Proposal → Won by Channel** (chart object present).
- Sample-row validations: Tracker!B6 (ONE_OF_LIST), Tracker!C6 (NUMBER_BETWEEN), Tracker!D6 (NUMBER_BETWEEN), Tracker!E6 (NUMBER_BETWEEN), Tracker!F6 (NUMBER_BETWEEN).
- Observed baseline Dashboard C6:C10: `210, 14, 0.06666666666666667, 0, 0`.

- **funnel_missing_key** (Tracker!A6 = blank, Tracker!B204 = Web): C6:C10 = `110, 9, 0.08181818181818182, 0, 2`; Tracker!H6 = Unlinked; Tracker!H204 = Unlinked. Matched expected; restoration verified.
- **lead-to-sale-funnel-conversion_zero_denominator** (Clear all other sample rows and set C6:F6 to explicit numeric zero): C6:C10 = `0, 0, blank, 0, 0`; Tracker!H6 = OK; Tracker!G6 = blank. Matched expected; restoration verified.

### subscription-cohort-retention.xlsx

Source SHA-256: `fcf8fa3ca391930d2198d2c6c16164059a6351d9b1b980932970e5cf68ae7fb2`

- Native Dashboard chart: **Assessed M1 → M2 → M3 Weighted Retention by Source** (chart object present).
- Sample-row validations: Tracker!A6 (DATE_BETWEEN), Tracker!B6 (ONE_OF_LIST), Tracker!C6 (NUMBER_BETWEEN), Tracker!D6 (NUMBER_BETWEEN), Tracker!E6 (NUMBER_BETWEEN), Tracker!F6 (NUMBER_BETWEEN).
- Observed baseline Dashboard C6:C10: `225, 0.8, 0.6088888888888889, 0, 0`.

- **retention_missing_month** (Tracker!A6 = blank, Tracker!B204 = Direct): C6:C10 = `125, 0.8, 0.616, 0, 2`; Tracker!J6 = Unlinked; Tracker!J204 = Unlinked. Matched expected; restoration verified.
- **subscription-cohort-retention_zero_denominator** (Clear all other sample rows and set C6:F6 to explicit numeric zero): C6:C10 = `0, blank, blank, 0, 0`; Tracker!J6 = OK; Tracker!G6 = blank. Matched expected; restoration verified.

### recurring-service-sla-performance.xlsx

Source SHA-256: `d08f22e2f42a0149764879f46b473974faafe2f2892a275856eb457d31afc0c1`

- Native Dashboard chart: **Assessed SLA Cases: Met vs Breached** (chart object present).
- Sample-row validations: Tracker!B6 (ONE_OF_LIST), Tracker!C6 (DATE_BETWEEN), Tracker!D6 (NUMBER_BETWEEN), Tracker!E6 (NUMBER_BETWEEN).
- Observed baseline Dashboard C6:C10: `5, 0.6, 20, 0, 0`.

- **sla_missing_alias** (Tracker!A7 = blank, Tracker!B204 = Support): C6:C10 = `4, 0.75, 5, 0, 2`; Tracker!F7 = Unlinked; Tracker!F204 = Unlinked. Matched expected; restoration verified.
- **recurring-service-sla-performance_all_blank** (Clear all sample inputs): C6:C10 = `0, blank, blank, 0, 0`; Tracker!F6 = blank. Matched expected; restoration verified.

### content-publication-cycle-time-analysis.xlsx

Source SHA-256: `4b1266b4ffee82a170e6f601cbbe12a101cdc8cf1cee4539c83b18545a758e55`

- Native Dashboard chart: **Assessed Production vs Post-ready Waiting Days by Channel** (chart object present).
- Sample-row validations: Tracker!B6 (ONE_OF_LIST), Tracker!C6 (DATE_BETWEEN), Tracker!D6 (DATE_BETWEEN), Tracker!E6 (DATE_BETWEEN).
- Observed baseline Dashboard C6:C10: `4, 5.5, 2.5, 0, 0`.

- **cycle_missing_alias** (Tracker!A6 = blank, Tracker!B204 = Blog): C6:C10 = `3, 6, 2.6666666666666665, 0, 2`; Tracker!I6 = Unlinked; Tracker!I204 = Unlinked. Matched expected; restoration verified.
- **cycle_missing_start** (Tracker!C6 = blank): C6:C10 = `3, 6, 2.6666666666666665, 1, 0`; Tracker!I6 = Held; Tracker!H6 = blank. Matched expected; restoration verified.

## Limits

No claim of exhaustive mutation coverage, actual operational results, native visual fidelity, Excel-engine compatibility, or certification. The separate local verifier checks XLSX packaging, cached sample values, formula presence, chart objects and validation. Native QA results above apply to the exact workbook digests listed.

## Dashboard design proof
Six exact revised source dashboard previews were directly rendered and checked against expected KPIs and chart source data. For content-publication-cycle-time, local renderer omitted the AVERAGEIFS chart values despite the correct source cache and native chart source Blog [3.5,3], Video [3,1], Email [2,3], Social/Other blank. A disposable copy removed only Dashboard formulas while preserving exact stored values, source chart/style; the original XLSX remained untouched. The labeled `content-publication-cycle-time-analysis-verified-static.png` is an accurate static source-layout snapshot of native-confirmed stored values, not evidence of native visual rendering. [Dashboard previews](previews/).
