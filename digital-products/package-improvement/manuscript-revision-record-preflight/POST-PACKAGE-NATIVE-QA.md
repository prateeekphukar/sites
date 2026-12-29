# Supplementary native Google Sheets QA — Manuscript Revision Record Preflight

2026-12-30, scoped synthetic checks on two exact blank XLSX editions. No manuscript text, real names, document or publishing actions. Source workbooks separately tested at Batch 25.

| Blank file | Exact SHA-256 | Populated formula/KPI comparisons | Initial/restored dashboard | Populated dashboard | Charts | CF rules |
|---|---|---:|---|---|---:|---:|
| manuscript-chapter-revision-word-count-reconcile.xlsx | 5b2cdb46a9ecc57b575b301415daaef5a5e463ecff9a60f76d200aa3c82db89f | 70/70 | 0,0,0,0 | 9,3,6,7 | 1 | 14 |
| manuscript-cross-reference-target-coverage-audit.xlsx | e6f770cf13cf9eab950f7b53ed2074e06145a728c7be5019c30927e44323eaba | 51/51 | 0,0,0,0,0,0 | 8,2,6,2,10,1 | 1 | 28 |

Both exact blank files were imported as distinct native synthetic QA copies. Verified the prepared input range was empty; entered all exact fictional source input rows (chapter A6:O16, cross-reference A6:O20; including intentional blank and numeric zero). Compared all corresponding formula outputs across chapter P6:U16 and cross-reference P6:R20, plus respective dashboard C6:C9/C6:C11, to source caches. 121/121 comparisons matched with no error; chapter complete Project A total 110 actual, 100 planned, +10; zero actual in second comparable row remains numeric zero. Cross-reference two required occurrences match the inventoried target, missing/stale/ambiguous evidence is held. Restored every populated input cell to blank, verified input range, all compared formula results, and KPI baselines returned exactly to original blank-import state. Each retained one native chart and reported CF rules as shown. Original source and distribution archive are unchanged.

Scope: functional import and calculated-value tests, not an assessment of native editor visual appearance, Microsoft Excel runtime, arbitrary edits, actual document cross-reference resolution, editorial quality, content scanning or measured human time saved. Native QA copy IDs remain private. Blank editions are distinct convenience copies, not new product types.
