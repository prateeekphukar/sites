# Native Google Sheets repair QA — assignment capacity

29 Dec 2026. Imported corrected synthetic source assignment-deadline-capacity-check.xlsx, SHA-256 80056fb8e022fc3ff959b14b09e8441a41b808325908c209ebf199c522805979. Three tabs, Assignment Readiness by Explicit Capacity chart and 58 conditional-formatting rules verified. No native visual rendering verified.

- Baseline Dashboard C6:C8 = [8,2,5], Tracker K6:N6 [6,0,Input ready,Enough entered hours].
- Clear A6 only: K/L blank, M Review missing assignment alias, N Held for review; dashboard [8,2,6].
- Set B204=Other while A204 absent: M/N show held, dashboard [9,2,7]. Wholly empty row205 remains blank.
- Clear B204, restore A6 exact original alias; dashboard [8,2,5], K:N original, row204/205 empty.
- This validates exact revised source native formulas on one synthetic copy. No shared permission changes, no personal data, private link omitted. Other Batch07 revised sources not native-tested unless specifically stated.

## Pantry use-first label date review
Corrected synthetic SHA-256 536198a8ffc867853c857af8d89c9dfb18a144e3feec204e15f05faa829d8dbb. Three tabs, chart Label-date Attention and Data Gaps by Location, 29 conditional-formatting rules. Clear A6: G6 blank, H6 Review missing item alias, Dashboard C6:C8 [1,0,4]. Restore A6 original alias: G6=2, H6 Recorded date ≤7 days, baseline [1,1,3]. Empty row205 blank. Native formula calculation and metadata verified, native visual rendering unverified; not food safety guidance.
