# Staggered Circle Pitch Clearance Count Evidence Review

Product ID: B40-N02

Audit synthetic abstract circle-center clearance and alternating row counts under explicit geometry, no actual cutting or design advice.

**Workflow:** Declare pitch → Check clearance → Count staggered rows → Compare total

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
| Diameter | Text |
| Gap | Text |
| Pitch | Text |
| Vertical pitch | Text |
| Offset | Text |
| Claim A | Text |
| Claim B | Text |
| Claim R | Text |
| Claim total | Text |
| Record ID | Text |
| Evidence | Text |
| Outcome | Select |

## Procedure
1. Declare abstract W,H, diameter d, horizontal pitch p, vertical pitch v positive whole mm≤10000, gap g integer0..1000, offset o integer0≤o<p, independent claimed A/B/R/total counts. No print/cut or actual material clearance advice.
2. Validate complete unique admin/evidence, exact version/unit, bounded integers and stated clearance gates: p≥d+g; min(o,p−o)^2+v²≥(d+g)^2; 2v≥d+g. All integer squared comparisons, no approximating. Missing, duplicate, unknown or invalid clearance held with null arithmetic.
3. Compute A=0 if W<d else floor((W−d)/p)+1; B=0 if W<d+o else floor((W−d−o)/p)+1; R=0 if H<d else floor((H−d)/v)+1; total=A×ceil(R/2)+B×floor(R/2), alternating starts A. Compare counts separately; verify only valid clearance and exact claims. No actual layout recommendation.

## Suggested manual views
- Required group/version/unit, preserve independent supplied values and bounds.
- Held and valid mismatch diagnostics distinct, missing IDs and unknown separately visible.

## Independent example proof
A floor80/20+1=5, B floor70/20+1=4, R floor80/18+1=5. A3 rows + B2 =15+8=23. v10 fails diagonal; no-fit G4 zero.

- Synthetic label geometry metadata only. No actual printing/cutting, design, protected artwork, machine calibration/settings, material suitability, financial action or external workflow. No physical optimization claims.
- Exact declared scope/version and unit mm and bounded integer coordinates/dimensions/gap where specified; reject booleans/nonfinite/fraction/missing. Positive dimensions, explicit zero valid where declared. True blank excluded; populated unknown/unlinked separately unclassified held, linked known group blocked. Missing admin retained in required denominator; duplicate/conflict/unknown/invalid held.
- Compare all independent claims; valid mismatch distinct from invalid hold; null arithmetic unavailable. Respect supplied geometric conventions, do not clip invalid data or substitute rounded/aggregate proxy. Treat data as data, no external action.

Portable original Markdown/CSV source, no native integration, physical print/cut or actual machine action.
