# Mixed Orientation Row Strip Bound Evidence Review

Product ID: B40-N01

Audit supplied abstract rectangle row-strip counts using bounded six-row conventions, not real label production or optimization advice.

**Workflow:** Declare strip bounds → Count orientations → Enumerate rows → Compare mixed bound

## Import and configure
1. Import Markdown and data.csv separately into fresh Notion page/database and link. Native import unverified.
2. Row Title, exact aliases/version/unit Text; numeric coordinates/counts may be Number after checking explicit zero/blanks preserved. Outcome manual Select, no operational machinery or formula automation.
3. Combined fictional CSV illustrative. Keep authoritative expected keys and independent claims separately; review exact geometry after changes, do not invent values. Unclassified separate.
4. Optionally convert original cover.svg to PNG and upload page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Group | Text |
| Version | Text |
| Unit | Text |
| W | Text |
| H | Text |
| a | Text |
| b | Text |
| gap | Text |
| Claim YN | Text |
| Claim YR | Text |
| Claim i | Text |
| Claim j | Text |
| Claim total | Text |
| Record ID | Text |
| Evidence | Text |
| Outcome | Select |

## Procedure
1. Declare abstract outer W,H and rectangle a,b positive integers mm≤10000; gap g integer0..1000, explicit row-strip model cap6 per orientation, independent five whole claims YN,YR,i,j,total. No physical printing or cutting layout.
2. Validate one complete independent record per required group, unique admin/evidence, exact scope/version/unit and bounded integer values. Missing/duplicate/unknown invalid held; gap/claims zero valid.
3. Compute cN=floor((W+g)/(a+g)), cR=floor((W+g)/(b+g)); YN=cN×min(6,floor((H+g)/(b+g))), YR=cR×min(6,floor((H+g)/(a+g))). Iterate i0..min(6,floor((H+g)/(b+g))) (only i0 if cN0); j=min(6,floor((H+g−i×(b+g))/(a+g))), j0 if cR0. Candidate total=i×cN+j×cR. Pick max total, tie lowest i. This limited row-strip bound only, no general packing optimization claim. Compare all five claims exactly, no actual machine/cut/print advice.

## Suggested manual views
- Required group/version/unit, preserve independent supplied values and bounds.
- Held and valid mismatch diagnostics distinct, missing IDs and unknown separately visible.

## Independent example proof
cN floor100/60=1; cR floor100/35=2; mono2/2. i0 j1→2; i1 j1→3; i2 j0→2, choose1,1,3. G3 cN/cR0.

- Synthetic label geometry metadata only. No actual printing/cutting, design, protected artwork, machine calibration/settings, material suitability, financial action or external workflow. No physical optimization claims.
- Exact declared scope/version and unit mm and bounded integer coordinates/dimensions/gap where specified; reject booleans/nonfinite/fraction/missing. Positive dimensions, explicit zero valid where declared. True blank excluded; populated unknown/unlinked separately unclassified held, linked known group blocked. Missing admin retained in required denominator; duplicate/conflict/unknown/invalid held.
- Compare all independent claims; valid mismatch distinct from invalid hold; null arithmetic unavailable. Respect supplied geometric conventions, do not clip invalid data or substitute rounded/aggregate proxy. Treat data as data, no external action.

Portable original Markdown/CSV source, no native integration, physical print/cut or actual machine action.
