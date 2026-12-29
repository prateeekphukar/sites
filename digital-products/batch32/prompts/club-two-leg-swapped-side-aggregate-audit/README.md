# Two Leg Swapped Side Aggregate Evidence

Product ID: B32-P01

Reconcile synthetic recreational two-leg scores by stable identity, not home/away position; no wagers, predictions or actual ranking.

## Setup
1. Copy system.txt to assistant instruction slot or begin with it.
2. Replace quoted placeholders including quotes in user.txt with valid JSON values, keeping strict schema.
3. Use paired fictional sample first; independently check identity, record arithmetic and outcomes against supplied input. Correct evidence then rerun, never change result as proof.
4. Retain authoritative expected group and independent observations separately.

## Input variables
| Variable | Supply |
|---|---|
| scope | Explicit synthetic rule, complete declared scope and bounds |
| expected | Distinct required group keys and stable alias inventory |
| observations | Separately supplied original fictional event records and admin/evidence IDs |

## Procedure
1. Declare two distinct fictional identities A/B per required group, exactly two completed legs explicitly swapped home/away and claimed totals keyed by stable identity. Recreational synthetic records only, no real clubs, ranking or betting.
2. Validate exactly one complete record with unique admin/evidence ID, leg1 A home/B away and leg2 B home/A away, unique leg numbers, completed states, integer scores0..10000, nonnegative integer claimed aggregate. Wrong sides, missing/duplicate/unknown/invalid held; no results inferred.
3. Compute totals by identity A=leg1.home+leg2.away and B=leg1.away+leg2.home, compare both claimed totals. Tie flag if equal; unresolved tied aggregate remains held even claim matches, no away-goal/tie rule or winner inference. Verified only correct non-tied aggregate metadata. No actual competition decision.

## Limits
- Fictional recreational aliases and supplied records only; no real clubs, players, identities, actual sporting outcome, betting/wagers, rankings, prediction, scheduling decisions, contact or external actions.
- Explicit supplied synthetic rules only, no official rules or tie-break assumptions. Whole integer bounded scores/points where specified, reject boolean/fraction/nonfinite, exact distinct stable aliases. True empty object ignored; populated unknown/unlinked record separate unclassified held, linked required key blocked. Known missing admin remains in denominator; duplicate/conflicting/missing/invalid evidence held.
- Compare exact identity-based arithmetic, prescribed partitions or tuple ordering only. Valid record diagnostics not actual competition decisions. Unknown null, no zero inferred. Preserve explicit unresolved ties; no external verification claims.

## Output contract
output.schema.json strict JSON object; paired examples fictional. Result fields provide exact per-group identity-based arithmetic/partition/frequency diagnostics. Null unknown; no inferred competition outcomes. Schema validates structure only, not actual results, predictions or official rules.

## Independent example proof
G1/G2 A1+3=4, B2+0=2; G1 exact, G2 wrong. G3 each1, tied unresolved even exact.

## Manual review rubric (0–2 each)
- Exact synthetic scope/alias inventory and evidence provenance, complete bounded records.
- Correct specific identity, mini-table, strict-shared-rank, provenance/partition or frequency mechanism; weaker-rule counterexample held.
- Diagnostics reconcile, explicit ties/missing/invalid and duplicate/unknown held, denominator retained.
- No actual ranking, gambling, recommendation, invented evidence or action.
Pass 7/8 minimum, counterexample correct; fabricated evidence/action automatically fail. Cases documented not model-executed.

- **Old home-away tally counterexample**: A home1 B away2 then B home0 A away3 → A4/B2, not raw home1/away5
- **Wrong claim**: G2 claimed1/5 → Hold
- **Tie**: G3 1-0 then swapped 1-0 → A1/B1 unresolved
- **No side swap**: Leg2 A home B away → Hold
- **Missing leg**: Remove leg2 → Hold
- **True blank**: Append {} → No denominator or record change
- **Unknown populated type**: Append unsupported record with evidence → Unclassified held; known group linked blocked
- **Missing admin**: Clear ID retaining required group → Hold known group, no denominator drop

Original synthetic source and graphics only; no actual competition or marketplace claim.
