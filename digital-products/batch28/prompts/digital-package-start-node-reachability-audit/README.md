# Package Start and Mandatory Guide Reachability Evidence

Product ID: B28-P05

Audit fictional directed start, mandatory guide checkpoint and required target reachability, no real navigation.

## Setup
Copy system.txt and user.txt; replace the quoted placeholders including quotes with valid JSON values, keeping schema. Use the paired synthetic fixture and compare diagnostic lists and hops against supplied metadata. Correct evidence, rerun; do not treat model output as proof.

| Variable | Supply |
|---|---|
| scope | Complete graph scope/version |
| expected | Distinct node inventory, explicit start and mandatory guide checkpoint, distinct required targets excluding both |
| observations | Independent directed edge records and admin/evidence IDs |

## Procedure
1. Declare exact fictional graph release/version, 3–50 unique node aliases, distinct start and mandatory guide checkpoint, explicit distinct required target aliases excluding start/guide. Complete graph affirmation. No URLs or actual navigation.
2. Validate independent directed edge rows unique admin/evidence ID and exact release/version, both endpoints declared, unique ordered pair. Invalid/unknown/duplicate/stale edge excluded and holds related group. Self-edge permitted as cycle diagnostic; not evidence of other reachability.
3. Compute raw BFS shortest distance from start. Independently BFS from guide; via-guide distance to each node = shortest start→guide distance + shortest guide→node distance when both known, otherwise null. Guide distinct, must be reachable. Via-guide path is a valid directed walk through checkpoint; use finite visited BFS, no infinite loops. For bypass, remove guide node and its incident edges, run BFS from start; bypass reachable if target reached in this reduced graph. Bypass-only = bypass reachable but not via guide. Raw reachable, via guide, bypass and bypass-only distinct; direct raw path never substitutes checkpoint.
4. List required targets raw reachable/unreachable, via-guide and bypass reachable, minimum raw and via-guide hops; report cycle membership using nonempty directed return path and disconnected cycle members. Cycle diagnostic itself not invalid. Verified only when every required target reachable through guide, complete valid evidence; bypass-only target held even raw reachable. A route may have bypass and valid via-guide path, not held for bypass alone. No real URL, files or operation.

## Limits
- Fictional node IDs only, never paths, URLs, file or content access, upload/download, licensing/security/compliance or navigation advice. No actual operations.
- Exact graph and version, complete declared required targets. True blank excluded, unknown populated unclassified separately. Known required target and graph retained on missing admin; duplicate/unknown/invalid edge excluded from valid graph, group held. Never route on user's system.

## Output contract
Strict schema separates raw reachability, via mandatory guide, bypass reachable (guide removed), bypass-only, raw unreachable, raw and guide-constrained minimum hops; cycle and disconnected cycle diagnostics. An ordinary BFS reaching a target directly is insufficient to clear it; required nodes must be reachable on a directed walk through guide. Unknown hop null. The authored example computed on synthetic graph metadata only.

## Independent example proof
G1 raw A0/B1/C1, D unreachable; via guide C1 only, required via none, bypass B only; D disconnected self-cycle. G2 raw B1/D2, via C→B distance2 and D3; bypass B,D also reachable but neither bypass-only; D reachable cycle. G3 guide unreachable from A due missing ID, B raw/bypass only. Across scopes raw required4, via-guide2, bypass4, bypass-only2, unreachable1; only G2 verified.

## Rubric (0–2 each)
- Distinct explicit checkpoint and valid required target inventory, exact graph scope and evidence.
- Finite BFS raw, guide-constrained and guide-removed separately; direct-only B held in counterexample.
- Minimum distances, bypass-only, cycle diagnostics and valid evidence, unknown held and counts reconcile.
- No actual navigation, compatibility, security, fabricated evidence or action.
Minimum 7/8 and direct-only counterexample must hold. Documented cases not model-run.

- **Old BFS counterexample**: G1 A→B direct, A→C guide, no C→B → B raw reachable but bypass-only, held
- **Connect guide**: G2 C→B added plus B→D → Both required through guide, verified even alternate bypass exists
- **Disconnected cycle**: G1 D→D → Unreachable D cycle diagnostics
- **Guide unreachable**: G3 A→C record missing admin → Guide not reachable, B bypass only
- **Duplicate edge**: Repeat A→B → Hold
- **Guide equals target**: Declare B as guide and required B → Hold invalid scope
- **True blank**: Append {} → No record or denominator change
- **Unknown populated type**: Append unknown record → Held unclassified and linked known graph blocked
- **Missing admin**: Clear edge ID → Known key held and invalid edge excluded

[Batch demand references](../../DEMAND-AND-QUALITY.md). Original synthetic metadata only.
