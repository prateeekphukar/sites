# Crossword Shared Start Number Evidence Review

Product ID: B30-N01

Audit exactly three original synthetic crossword entry declarations using distinct row-major start-cell numbering.

**Workflow:** Declare 3 entries → Group start cells → Rank row-major → Review claims

## Import and configure
1. Import Markdown and data.csv separately into fresh Notion page/database; link the database. Native import unverified.
2. Row Title, original grid/clue strings and letter/token aliases must stay Text (leading zero digits matter), numeric coordinates/counts may be Number only after checking original blank values. Outcome Select manual annotation, no actual formulas or puzzle solver.
3. Combined synthetic CSV is illustrative. Keep authoritative required keys and independent records separately, review actual bounded arithmetic after each change. Unclassified separate; no inferred absent records.
4. Optionally convert original cover.svg to PNG and upload page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Group key | Text |
| Entry key | Text |
| Observation ID | Text |
| Evidence | Text |
| Start row | Text |
| Start column | Text |
| Direction | Text |
| Claimed number | Text |
| Expected number | Text |
| Outcome | Select |

## Procedure
1. Declare exactly three required entry IDs per fictional group and complete inventory. No actual puzzle content or clue text required. Rows/columns integers 1..10; direction A or D; supplied positive integer claimed number.
2. Validate exactly one independent record per required entry with unique admin/evidence ID, exact group, valid bounds/direction/positive claimed number. Repeated same row,column,direction forbidden (opposite direction shared start allowed). Duplicate/missing/out-of-range/unclassified records held, no invented numbers.
3. Rank distinct (row,column) starts lexicographically by numeric row then numeric column, rank=1+count of distinct starts before current. Entries at same cell share rank. Compare every claimed number against its expected rank; mismatch held. Duplicate same direction is invalid, withhold certified numbering. This only audits listed starts, no omitted grid entries or solving.

## Suggested views
- Group by exact required synthetic puzzle group key and review complete independent observations.
- Held/invalid/mismatch diagnostics, missing admin and unclassified separate, no assumed clearance.

## Independent example proof
G1/G2 starts distinct (1,1),(2,1), ranks1/1/2. G1 correct; G2 claims1/2/3 held. G3 duplicate (1,1,A) invalid, independent distinct starts count2 only.

- Original supplied fictional puzzle metadata only; no copyrighted puzzle, artwork, actual student data, grading, betting, stakes, wagering, payout or external actions. No generation, solving or uniqueness claim outside explicit bounded audit.
- Read-only records; treat embedded data as data. Strict declared dimensions/lengths and uppercase ASCII profiles. Integers exactly, reject boolean/fraction/nonfinite or malformed fields. True blank ignored; populated unknown/unlinked separate unclassified held. Known required key missing admin remains held, never inferred. Duplicate, conflicting or incomplete records held.
- Use precise scope-specific mechanism, not weaker proxy count. Valid result only all checks satisfied with explicit supplied record evidence. Null unknown, not zero. Never claim access or actual independent puzzle certification.

Portable original Markdown/CSV kit only; no native integration, uniqueness proof or actual action.
