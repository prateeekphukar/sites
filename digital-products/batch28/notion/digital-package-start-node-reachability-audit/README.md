# Package Start and Mandatory Guide Reachability Evidence Review

Product ID: B28-N03

Audit fictional directed start, mandatory guide checkpoint and required target reachability, no real navigation.

**Workflow:** Declare mandatory guide → Traverse raw/via guide/bypass separately → Review bypass-only and unreachable targets

## Import
Import Markdown and data.csv separately into a new Notion page/database; link. Native import unverified. Row Title, all IDs/version/node aliases Text, Outcome manual Select. Combined CSV repeats expected graph metadata per observation; retain authoritative required nodes and independent edge records separately; do not count repeated required targets. Re-evaluate manually, no automated traversal in Notion. Optionally convert original cover.svg to PNG and upload.

| Property | Suggested type |
|---|---|
| Row | Title |
| Graph key | Text |
| Release | Text |
| Version | Text |
| Start | Text |
| Guide | Text |
| Required targets | Text |
| Edge ID | Text |
| Evidence | Text |
| From | Text |
| To | Text |
| Outcome | Select |

## Procedure
1. Declare exact fictional graph release/version, 3–50 unique node aliases, distinct start and mandatory guide checkpoint, explicit distinct required target aliases excluding start/guide. Complete graph affirmation. No URLs or actual navigation.
2. Validate independent directed edge rows unique admin/evidence ID and exact release/version, both endpoints declared, unique ordered pair. Invalid/unknown/duplicate/stale edge excluded and holds related group. Self-edge permitted as cycle diagnostic; not evidence of other reachability.
3. Compute raw BFS shortest distance from start. Independently BFS from guide; via-guide distance to each node = shortest start→guide distance + shortest guide→node distance when both known, otherwise null. Guide distinct, must be reachable. Via-guide path is a valid directed walk through checkpoint; use finite visited BFS, no infinite loops. For bypass, remove guide node and its incident edges, run BFS from start; bypass reachable if target reached in this reduced graph. Bypass-only = bypass reachable but not via guide. Raw reachable, via guide, bypass and bypass-only distinct; direct raw path never substitutes checkpoint.
4. List required targets raw reachable/unreachable, via-guide and bypass reachable, minimum raw and via-guide hops; report cycle membership using nonempty directed return path and disconnected cycle members. Cycle diagnostic itself not invalid. Verified only when every required target reachable through guide, complete valid evidence; bypass-only target held even raw reachable. A route may have bypass and valid via-guide path, not held for bypass alone. No real URL, files or operation.

## Suggested views
- Group independently by graph key, version, start and guide; preserve edge evidence and separate expected targets.
- Raw reachability, via guide, bypass-only, cycles and invalid edges manual review annotations. Do not clear target reached only by a bypass.

## Independent example proof
G1 raw A0/B1/C1, D unreachable; via guide C1 only, required via none, bypass B only; D disconnected self-cycle. G2 raw B1/D2, via C→B distance2 and D3; bypass B,D also reachable but neither bypass-only; D reachable cycle. G3 guide unreachable from A due missing ID, B raw/bypass only. Across scopes raw required4, via-guide2, bypass4, bypass-only2, unreachable1; only G2 verified.

- Fictional node IDs only, never paths, URLs, file or content access, upload/download, licensing/security/compliance or navigation advice. No actual operations.
- Exact graph and version, complete declared required targets. True blank excluded, unknown populated unclassified separately. Known required target and graph retained on missing admin; duplicate/unknown/invalid edge excluded from valid graph, group held. Never route on user's system.

[Batch demand references](../../DEMAND-AND-QUALITY.md). Portable Markdown and CSV only; no native integration or actual operation.
