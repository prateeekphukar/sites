# Peedeefff Sheets Kit • Batch 06

Six original operations/review workflows with high-contrast navy/teal styling, large dashboard KPI cards, meaningful chart titles, status highlights, input validation, 200 preallocated tracker rows, blank-row guards, and fictional negative-case examples.

| Workbook | Workflow family |
|---|---|
| scope-baseline-delta-review.xlsx | Separate signed baseline/proposed hours into approved change vs held change. Exact baseline and proposed version must differ and both must match approval pins; stale approval, missing evidence and identical versions stay held. |
| handoff-exception-remediation-gate.xlsx | Track delivery handoff blockers, remediation state, target vs actual recheck version and evidence. A stale version, failure, missing evidence or absent recheck cannot clear a blocker. |
| support-policy-evidence-escalation-review.xlsx | Manually flag conflicting, outdated, exception-request and missing policy-source evidence; verify exact version. Grounding alone does not approve any response. |
| client-feedback-conflict-resolution-log.xlsx | Resolve competing feedback only with manually verified authority and a decision reference pinned to the exact current feedback/target version. |
| change-impact-dependency-review-matrix.xlsx | Require assessed and decision versions matching the proposed change, owner acknowledgement, and mitigation evidence for high/critical downstream dependencies. |
| acceptance-defect-retest-coverage.xlsx | Track exact current-version retest coverage separately from pass status. A current failed result counts as covered but unresolved; stale or missing evidence does not count. |

Workflow-family keys are included in the manifest. Equivalent Notion or Obsidian files are format variants, not additional unique families.

## Market references

Public market context (not copied templates, code, or data):

- Scope tracking: https://www.etsy.com/listing/4559090784/freelancer-scope-creep-tracker
- Handoff workflow: https://www.notion.com/templates/client-project-handover-kit
- Grounded support review workflows: https://n8n.io/workflows/17988-triage-support-tickets-and-draft-safe-replies-with-openai-gmail-and-data-tables/

The workbooks are independent implementations and contain no third-party template content, API integration or claims of market sales.

## Import and use

Upload XLSX to Drive, open with Google Sheets and save in native format if desired. Replace fictional data in white input cells; preserve teal formula cells. Inspect formulas, charts, validation and formatting after conversion. Native Google Sheets import or independent spreadsheet-engine calculation has not been verified; the supplied deliverables are reproducibly generated XLSX files. Use case-sensitive exact versions and evidence aliases. A reference's presence merely records an assertion; verify evidence in the underlying authorized system. Blank input rows remain formula-blank and do not produce a recorded decision.

## Rebuild and validate

```sh
python -m pip install xlsxwriter openpyxl
python build_sheets.py
python verify_sheets.py
```

Verification checks workbook packaging, chart titles, validation and conditional formatting objects, expected formula rows, blank cached values, balanced tokenized formula syntax, independently expected demo formula cells and KPI values. Synthetic negative cases include stale/missing approval pins, same baseline/proposal versions, negative approved effort change, failed retests, outdated policy versions, contradictions, approval source gaps, stale feedback resolution and assessment/decision versions, and missing retest evidence. Formula results are cached examples cross-checked against independent expected values; this is not a complete spreadsheet recalculation engine test.

All records are fictional. No purchases, account actions, support replies, approvals, customer instructions, notifications, tests, deployments, risk decisions, or representations of legal acceptance are carried out by these sheets. Use appropriate human review and authorized evidence-management workflows. These are general-purpose planning controls, not professional legal, contractual, safety, accounting or employment advice.

## Independent native Google Sheets QA (29 Dec 2026)

The scope-baseline-delta-review workbook was imported as a private native Sheets QA copy with fictional data. The three tabs, chart title, 21 Tracker conditional format rules, numeric/list validation and exact formulas were verified by readback. Changing synthetic Tracker J6 from prop-v2 to stale prop-v1 changed L6/M6 from 4/0 to 0/4 and N6 to “Review approval version”; Dashboard approved/held changed 2/15 to -2/19. Restoring prop-v2 restored 4/0 and 2/15. Source XLSX remained unchanged. Native visual rendering was not inspected. The other five Batch06 workbooks remain native-import unverified; generation verification.json records the generator-side checks, distinct from this post-build test.

## Missing administrative alias repair (29 Dec 2026)

The six repaired XLSX sources preserve all original cached data, dashboard formulas and chart cache, styles, validations, and original ZIP components other than Tracker sheet XML. Across 2,000 Tracker formula cells, the former A-only blank shortcut is replaced by an input-range COUNTA blank test and an explicit missing-row-ID review gate. Completely empty inputs remain blank. Acceptance coverage uses “Missing current evidence” and its gate uses “Review missing row ID” so a populated criterion is unresolved rather than omitted from coverage. Scope retains the signed raw proposal delta in K when numeric inputs exist; the N gate holds the missing ID, L excludes the unapproved change and M retains the raw delta as held. Partially populated rows without numeric inputs do not invent a delta. Normal formula bodies are retained.

The revised generator reproduces every staged worksheet value and formula (2,074 formulas including dashboards), independently compared against temporary rebuilds. All 63 original demo formula cells, 18 KPI values and chart/validation/packaging checks passed the original static verifier. Original baseline verification.json is unchanged.

Reproduce missing ID regression with `python verify_missing_id_recalc.py` (requires openpyxl and LibreOffice Calc). This makes disposable synthetic copies, clears A6 on a previously recorded sample, enters “Other” in B204 with missing A204, keeps row 205 wholly empty, recalculates and checks the missing-ID statuses, acceptance coverage, scope raw/approved/held values and dashboard totals. Expected combined-mutation KPIs C6:C8 are:

| Workbook | Expected KPI after mutation |
|---|---|
| acceptance-defect-retest-coverage | 7, 1/7, 7 |
| change-impact-dependency-review-matrix | 8, 0, 5 |
| client-feedback-conflict-resolution-log | 7, 0, 7 |
| handoff-exception-remediation-gate | 6, 6, 3 |
| scope-baseline-delta-review | 38, -2, 19 |
| support-policy-evidence-escalation-review | 6, 6, 1 |

These are independently specified expected outcomes, not a claim of engine recalculation on their own. Source XLSX files are not modified by the mutation runner.

**Current exact-source native correction QA:** All six revised workbooks now successfully converted to private native Sheets and passed missing-alias, partially populated row, blank-row and baseline restoration tests. Scope stale approval version also retested. See [NATIVE-REPAIR-QA.md](NATIVE-REPAIR-QA.md) for exact hashes and results. The earlier paragraph describes the pre-correction source; current native tests supersede its native-coverage limitation. Native visual rendering remains unverified. No claim that the optional Calc reproduction ran successfully.
