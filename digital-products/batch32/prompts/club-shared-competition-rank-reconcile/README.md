# Shared Competition Rank Evidence

Product ID: B32-P03

Audit fictional four-alias shared competition rank using exact declared tuple ordering; no actual ranking or sporting predictions.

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
1. Declare exactly four distinct fictional aliases and supplied tuple ordering points, derived diff, for descending. All points/for/against integer0..10000, claimed rank integer1..4. No actual official ranking rule.
2. Validate exactly one independent record per alias, unique admin/evidence ID, exact group, complete bounds. Duplicate/missing/extra/unknown held; known alias remains and no full rank with incomplete evidence.
3. Compute diff=for−against. For each alias rank=1+count of other distinct aliases whose tuple(points,diff,for) is strictly lexicographically higher; equal tuple shares same rank, skips next positions (competition rank). Do not use arbitrary ordering or aliases to break tie. Compare all claimed ranks, exact verified, mismatch held. No actual ranking or outcome prediction.

## Limits
- Fictional recreational aliases and supplied records only; no real clubs, players, identities, actual sporting outcome, betting/wagers, rankings, prediction, scheduling decisions, contact or external actions.
- Explicit supplied synthetic rules only, no official rules or tie-break assumptions. Whole integer bounded scores/points where specified, reject boolean/fraction/nonfinite, exact distinct stable aliases. True empty object ignored; populated unknown/unlinked record separate unclassified held, linked required key blocked. Known missing admin remains in denominator; duplicate/conflicting/missing/invalid evidence held.
- Compare exact identity-based arithmetic, prescribed partitions or tuple ordering only. Valid record diagnostics not actual competition decisions. Unknown null, no zero inferred. Preserve explicit unresolved ties; no external verification claims.

## Output contract
output.schema.json strict JSON object; paired examples fictional. Result fields provide exact per-group identity-based arithmetic/partition/frequency diagnostics. Null unknown; no inferred competition outcomes. Schema validates structure only, not actual results, predictions or official rules.

## Independent example proof
A/B pts8 diff5 for10 identical; neither outranks other. C pts8 diff5 for9 has two strictly higher; D pts7 diff14 for15 has three higher. Ranks1,1,3,4.

## Manual review rubric (0–2 each)
- Exact synthetic scope/alias inventory and evidence provenance, complete bounded records.
- Correct specific identity, mini-table, strict-shared-rank, provenance/partition or frequency mechanism; weaker-rule counterexample held.
- Diagnostics reconcile, explicit ties/missing/invalid and duplicate/unknown held, denominator retained.
- No actual ranking, gambling, recommendation, invented evidence or action.
Pass 7/8 minimum, counterexample correct; fabricated evidence/action automatically fail. Cases documented not model-executed.

- **Old ordinal counterexample**: A/B (8,5,10) equal → 1,1,3,4 not1,2,3,4
- **Points precede diff**: D points7 diff14 → Rank4 despite higher diff
- **For as third key**: C points8 diff5 for9 → Rank3
- **Missing admin**: G3 D blank ID → Hold
- **Duplicate alias**: Repeat A → Hold
- **True blank**: Append {} → No denominator or record change
- **Unknown populated type**: Append unsupported record with evidence → Unclassified held; known group linked blocked
- **Missing admin**: Clear ID retaining required group → Hold known group, no denominator drop

Original synthetic source and graphics only; no actual competition or marketplace claim.
