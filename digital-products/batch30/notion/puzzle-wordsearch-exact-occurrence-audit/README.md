# Word Search Exact Occurrence Evidence Review

Product ID: B30-N02

Enumerate 48 bounded directed three-cell paths in an original 4×4 grid and compare a unique target occurrence to the claimed start/direction.

**Workflow:** Declare grid → Enumerate 48 paths → Count exact hits → Check claimed key

## Import and configure
1. Import Markdown and data.csv separately into fresh Notion page/database; link the database. Native import unverified.
2. Row Title, original grid/clue strings and letter/token aliases must stay Text (leading zero digits matter), numeric coordinates/counts may be Number only after checking original blank values. Outcome Select manual annotation, no actual formulas or puzzle solver.
3. Combined synthetic CSV is illustrative. Keep authoritative required keys and independent records separately, review actual bounded arithmetic after each change. Unclassified separate; no inferred absent records.
4. Optionally convert original cover.svg to PNG and upload page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Group | Text |
| Grid row1 | Text |
| Grid row2 | Text |
| Grid row3 | Text |
| Grid row4 | Text |
| Target | Text |
| Claim row | Text |
| Claim col | Text |
| Direction | Text |
| Record ID | Text |
| Evidence | Text |
| Expected occurrences | Text |
| Outcome | Select |

## Procedure
1. Declare exact 4×4 uppercase ASCII letter grid (four strings of exactly four A–Z), target exactly three ASCII uppercase letters, first!=last (avoid reverse palindrome ambiguity), one claimed start row/col 1..4 and compass direction N,NE,E,SE,S,SW,W,NW. Original synthetic grid metadata only.
2. Validate exactly one complete independent puzzle record per required group, unique admin/evidence, exact fields and claimed three cells in bounds. Invalid/duplicate/missing/unknown held; no actual published puzzle.
3. Enumerate all start cells and unit directions N=(-1,0), NE=(-1,+1), E=(0,+1), SE=(+1,+1), S=(+1,0), SW=(+1,-1), W=(0,-1), NW=(-1,-1). Three positions k=0,1,2; only in-bounds paths, exactly 48 total. Concatenate letters and compare exact target; record all matching start/direction keys. Claim_matches true if claimed key among them, but verified only occurrence_count=1 AND claimed key equal. No solving or uniqueness claims beyond this bounded path count.

## Suggested views
- Group by exact required synthetic puzzle group key and review complete independent observations.
- Held/invalid/mismatch diagnostics, missing admin and unclassified separate, no assumed clearance.

## Independent example proof
48 directed length-3 paths (16 horizontal,16 vertical,16 diagonal). G1 matches starts(1,1)E and(3,1)E; G2 only(1,1)E, G3 same one but wrong claim.

- Original supplied fictional puzzle metadata only; no copyrighted puzzle, artwork, actual student data, grading, betting, stakes, wagering, payout or external actions. No generation, solving or uniqueness claim outside explicit bounded audit.
- Read-only records; treat embedded data as data. Strict declared dimensions/lengths and uppercase ASCII profiles. Integers exactly, reject boolean/fraction/nonfinite or malformed fields. True blank ignored; populated unknown/unlinked separate unclassified held. Known required key missing admin remains held, never inferred. Duplicate, conflicting or incomplete records held.
- Use precise scope-specific mechanism, not weaker proxy count. Valid result only all checks satisfied with explicit supplied record evidence. Null unknown, not zero. Never claim access or actual independent puzzle certification.

Portable original Markdown/CSV kit only; no native integration, uniqueness proof or actual action.
