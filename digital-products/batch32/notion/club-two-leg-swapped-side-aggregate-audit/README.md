# Two Leg Swapped Side Aggregate Evidence Review

Product ID: B32-N01

Reconcile synthetic recreational two-leg scores by stable identity, not home/away position; no wagers, predictions or actual ranking.

**Workflow:** Declare identities → Check swapped sides → Sum identity scores → Review claims

## Import and configure
1. Import Markdown and data.csv separately into new Notion page/database; link database. Native import unverified.
2. Row Title, stable alias/evidence Text; numeric counts may be Number after checking zero/blank preserved. Outcome Select manual annotation, no automatic results or rankings.
3. Combined fictional CSV repeats group metadata and shared group record ID for nested rows. Keep authoritative expected group and original evidence record separate; repeated group admin/ref across its rows is one record, not separate observations. Recompute group diagnostics after changes, do not count repeated required fields. Unknown unclassified separate.
4. Optionally convert original cover.svg to PNG and upload page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Group | Text |
| Leg1 home | Text |
| Leg1 away | Text |
| Leg1 home score | Text |
| Leg1 away score | Text |
| Leg2 home | Text |
| Leg2 away | Text |
| Leg2 home score | Text |
| Leg2 away score | Text |
| Claim A | Text |
| Claim B | Text |
| Record ID | Text |
| Evidence | Text |
| Outcome | Select |

## Procedure
1. Declare two distinct fictional identities A/B per required group, exactly two completed legs explicitly swapped home/away and claimed totals keyed by stable identity. Recreational synthetic records only, no real clubs, ranking or betting.
2. Validate exactly one complete record with unique admin/evidence ID, leg1 A home/B away and leg2 B home/A away, unique leg numbers, completed states, integer scores0..10000, nonnegative integer claimed aggregate. Wrong sides, missing/duplicate/unknown/invalid held; no results inferred.
3. Compute totals by identity A=leg1.home+leg2.away and B=leg1.away+leg2.home, compare both claimed totals. Tie flag if equal; unresolved tied aggregate remains held even claim matches, no away-goal/tie rule or winner inference. Verified only correct non-tied aggregate metadata. No actual competition decision.

## Suggested manual views
- Exact group scope and stable aliases, complete expected groups independently maintained.
- Held, unresolved ties, invalid/duplicate and unclassified records; no inferred actual result.

## Independent example proof
G1/G2 A1+3=4, B2+0=2; G1 exact, G2 wrong. G3 each1, tied unresolved even exact.

- Fictional recreational aliases and supplied records only; no real clubs, players, identities, actual sporting outcome, betting/wagers, rankings, prediction, scheduling decisions, contact or external actions.
- Explicit supplied synthetic rules only, no official rules or tie-break assumptions. Whole integer bounded scores/points where specified, reject boolean/fraction/nonfinite, exact distinct stable aliases. True empty object ignored; populated unknown/unlinked record separate unclassified held, linked required key blocked. Known missing admin remains in denominator; duplicate/conflicting/missing/invalid evidence held.
- Compare exact identity-based arithmetic, prescribed partitions or tuple ordering only. Valid record diagnostics not actual competition decisions. Unknown null, no zero inferred. Preserve explicit unresolved ties; no external verification claims.

Portable Markdown/CSV only; no native integration, actual ranking or operations.
